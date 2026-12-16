"""Opt-in assessment and Markdown lint support for the local verifier."""
from graphlib import CycleError, TopologicalSorter
import json
import re

PROFILES = ('frontier', 'standard', 'explicit')
SHA256 = re.compile(r'[a-f0-9]{64}')
RULE = re.compile(
    r'(?P<subject>.+?)\s+(?P<rule>MUST NOT|MUST|ALWAYS|NEVER)\s+(?P<action>.+)'
)
DEFINITION = re.compile(r'Definition of (.+?):\s*(.+)', re.IGNORECASE)


def lint_conflicts(root):
    rules = {}
    definitions = {}
    findings = []
    for directory in ('01-Core', '02-Workflow', '05-Design-System'):
        for path in sorted((root / directory).rglob('*.md')):
            fenced = False
            for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                line = line.strip()
                if line.startswith(('###', '>')):
                    continue
                if line.startswith(('~~~', chr(96) * 3)):
                    fenced = not fenced
                if fenced:
                    continue
                line = line.strip('-* ').replace('**', '')
                location = f'{path.relative_to(root).as_posix()}:{number}'
                rule = RULE.fullmatch(line)
                if rule:
                    subject = rule['subject'].casefold()
                    action = rule['action'].strip('.').casefold()
                    polarity = rule['rule'] in ('MUST', 'ALWAYS')
                    opposite = rules.get((subject, action, not polarity))
                    if opposite:
                        findings.append(f'{opposite} and {location}: opposite directives for {subject} / {action}')
                    rules.setdefault((subject, action, polarity), location)
                definition = DEFINITION.fullmatch(line)
                if definition:
                    term, value = (part.strip().casefold() for part in definition.groups())
                    previous = definitions.setdefault(term, (value, location))
                    if previous[0] != value:
                        findings.append(f'{previous[1]} and {location}: divergent explicit definitions of {term}')
    return findings


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def valid_hash(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def evidence_valid(items, root, safe_path, sha):
    if not isinstance(items, list) or not items:
        return False
    for entry in items:
        if not isinstance(entry, dict) or not nonempty(entry.get('path')) or not valid_hash(entry.get('sha256')):
            return False
        try:
            path = safe_path(root, entry['path'])
            if not path.stat().st_size or sha(path) != entry['sha256']:
                return False
        except (ValueError, OSError):
            return False
    return True


def graph_errors(nodes, root, safe_path, sha):
    if not isinstance(nodes, list):
        return ['Subgoals must be an array.']
    graph = {}
    statuses = {}
    errors = []
    for node in nodes:
        if not isinstance(node, dict):
            errors.append('Invalid subgoal.')
            continue
        key = node.get('id')
        deps = node.get('depends_on')
        status = node.get('status')
        if not nonempty(key) or key in graph or not isinstance(deps, list) or not all(map(nonempty, deps)):
            errors.append('Subgoals need unique nonempty IDs and a list of dependency IDs.')
            continue
        graph[key] = deps
        statuses[key] = status
        if not nonempty(node.get('exit_condition')) or status not in ('pending', 'done', 'blocked', 'invalidated'):
            errors.append(f'{key}: missing exit condition or invalid status.')
        if status == 'done':
            if node.get('checked_at') not in ('midflight', 'delivery') or not evidence_valid(node.get('evidence'), root, safe_path, sha):
                errors.append(f'{key}: done requires checked_at and current evidence.')
    for key, deps in graph.items():
        if any(dep not in graph for dep in deps):
            errors.append(f'{key}: dependency refers to an unknown subgoal.')
        if statuses[key] == 'done' and any(statuses.get(dep) != 'done' for dep in deps):
            errors.append(f'{key}: prerequisite subgoal is unresolved.')
    try:
        tuple(TopologicalSorter(graph).static_order())
    except CycleError:
        errors.append('Subgoal graph contains a dependency cycle.')
    return errors


def grade(record, root, safe_path, sha):
    if not isinstance(record, dict) or record.get('schema') != '4.0':
        raise ValueError('Expected a V4 task assessment (schema 4.0).')
    if record.get('profile') not in PROFILES:
        raise ValueError('Choose a supported model profile.')
    intent = record.get('intent')
    if not isinstance(intent, dict) or not nonempty(intent.get('restatement')) or intent.get('confidence') not in ('high', 'medium', 'low'):
        raise ValueError('Record the intended outcome and confidence.')
    design = record.get('design_read')
    if design is not None:
        if not isinstance(design, dict) or not nonempty(design.get('sentence')) or type(design.get('draft')) is not bool:
            raise ValueError('Design Read needs a sentence and draft status.')
        dials = design.get('dials')
        if not isinstance(dials, dict) or set(dials) != {'energy', 'rhythm', 'motion'} or any(type(v) is not int or not 1 <= v <= 3 for v in dials.values()):
            raise ValueError('Design Read dials must be integers from 1 to 3.')
    checks = record.get('checks')
    if not isinstance(checks, dict):
        raise ValueError('Assessment requires independently recorded checks.')
    errors = graph_errors(record.get('subgoals'), root, safe_path, sha)
    if isinstance(record['subgoals'], list):
        errors.extend(f"{node['id']}: subgoal remains unresolved." for node in record['subgoals']
                      if isinstance(node, dict) and nonempty(node.get('id')) and node.get('status') != 'done')
    expected = {
        'completion': ('pass', 'fail', 'unverified'),
        'compliance': ('pass', 'fail', 'unverified'),
        'craft': ('pass', 'warn', 'fail', 'not_applicable', 'unverified'),
        'alignment': ('aligned', 'partial', 'misaligned', 'unverified'),
    }
    for name, statuses in expected.items():
        item = checks.get(name)
        if not isinstance(item, dict) or item.get('status') not in statuses:
            errors.append(f'{name}: missing assessment or invalid status.')
            continue
        status = item['status']
        if status == 'not_applicable' and name == 'craft' and design is None:
            continue
        if status not in ('pass', 'aligned'):
            errors.append(f'{name}: recorded judgment is {status}.')
        elif not evidence_valid(item.get('evidence'), root, safe_path, sha):
            errors.append(f'{name}: current, nonempty evidence is required.')
        if name == 'compliance' and status == 'pass' and item.get('violations'):
            errors.append('compliance: pass contradicts recorded violations.')
        if name == 'craft' and status == 'pass' and design is None:
            errors.append('craft: an applicable UI assessment requires a Design Read.')
    cache = record.get('cache')
    if cache is not None and (not isinstance(cache, dict) or not valid_hash(cache.get('prefix_hash')) or type(cache.get('invalidated')) is not bool):
        errors.append('cache: expected a SHA-256 prefix hash and explicit invalidation status.')
    return errors


def bounded_handoff(record):
    if not isinstance(record, dict) or record.get('version') != '4.0' or record.get('profile') not in PROFILES:
        raise ValueError('Expected a V4 recovery record with an allowed profile.')
    if record.get('source') not in ('recovered', 'rederived') or not nonempty(record.get('task')):
        raise ValueError('Label the recovery source and provide a one-line task outcome.')
    if record.get('intent_confidence') not in ('high', 'medium', 'low') or not valid_hash(record.get('cache_prefix_hash')):
        raise ValueError('Record intent confidence and the SHA-256 of the expected prefix.')
    for key in ('clarifications','subgoals','open_questions'):
        if not isinstance(record.get(key), list):
            raise ValueError(f'{key} must be an array.')
    if not all(nonempty(item) for item in record['open_questions']):
        raise ValueError('Open questions must be nonempty strings.')
    if not all(isinstance(item, dict) and nonempty(item.get('q')) and nonempty(item.get('a'))
               for item in record['clarifications']):
        raise ValueError('Clarifications need a question and an answer.')
    for item in record['subgoals']:
        if (not isinstance(item, dict) or not nonempty(item.get('id'))
                or item.get('status') not in ('pending','done','blocked','invalidated')
                or ('evidence' in item and not valid_hash(item['evidence']))
                or (item.get('status') == 'done' and not valid_hash(item.get('evidence')))):
            raise ValueError('Subgoals need an ID and status. Done requires an evidence hash.')
    if record.get('design_read') is not None and not nonempty(record['design_read']):
        raise ValueError('Design Read must be a sentence or null.')
    text = json.dumps(record, ensure_ascii=False, separators=(',', ':')) + '\n'
    if len(text.encode('utf-8')) <= 400:
        return text
    try:
        import tiktoken
    except ModuleNotFoundError as error:
        raise ValueError('Install optional tiktoken to count a handoff over 400 bytes.') from error
    size = max(len(tiktoken.get_encoding(encoding).encode_ordinary(text))
               for encoding in ('cl100k_base','o200k_base'))
    if size > 400:
        raise ValueError(f'Handoff has {size} tokens. Condense it to 400 and preserve material blockers.')
    return text
