#!/usr/bin/env python3
"""Local evidence and stage-gate verifier; no automatic deployment or enforcement."""
import argparse
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parents[2]
PREFIX_FILES = ('VERSION', '01-Core/Instruction-Priority.md', '01-Core/Mandatory-Rules.md')
VERSION = (ROOT / 'VERSION').read_text().strip()
REGISTRY = json.loads((ROOT / '06-Verification/Gates/gates.json').read_text())
PHASES, FLAGS = REGISTRY['phases'], REGISTRY['flags']
TARGETS = ('concept', 'functional_prototype', 'development_complete', 'release_candidate', 'launch_ready', 'live')
METHODS = ('manual', 'automated_or_manual', 'reviewer', 'authority')
RECOVERY_MAX_BYTES = 2048
STATUSES = ('passed', 'failed', 'blocked', 'pending', 'unverified')
EXCLUDED = {'.git', '.engineering', 'node_modules', '.venv', 'venv', '__pycache__', '.pytest_cache', '.mypy_cache'}


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()


def load(p):
    return json.loads(p.read_text(encoding='utf-8'))


def save(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + '.' + uuid.uuid4().hex + '.tmp')
    tmp.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    os.replace(tmp, p)


def safe_path(project, raw):
    p = Path(raw)
    if p.is_absolute() or '..' in p.parts:
        raise ValueError('Evidence must be a relative path inside project.')
    full = project / p
    if not full.resolve().is_relative_to(project.resolve()) or not full.is_file() or any(x.is_symlink() for x in (full, *full.parents) if x != project and x.is_relative_to(project)):
        raise ValueError(f'Missing or unsafe evidence: {raw}')
    return full


def state_path(project):
    p = project / '.engineering/state.json'
    if not p.resolve().is_relative_to(project.resolve()) or p.parent.is_symlink() or p.is_symlink():
        raise ValueError('Unsafe state path.')
    return p


def integrity():
    m = load(ROOT / 'manifest.json')
    if not isinstance(m, dict): return ['Invalid manifest object.']
    errors = [] if m.get('version') == VERSION else ['Manifest version mismatch.']
    if not isinstance(m.get('files'),dict): return errors+['Invalid manifest file registry.']
    for rel, digest in m['files'].items():
        try:
            if not isinstance(digest,str) or not re.fullmatch(r'[a-f0-9]{64}',digest): raise ValueError(f'Invalid manifest digest: {rel}')
            if Path(rel).as_posix()!=rel: raise ValueError(f'Noncanonical manifest path: {rel}')
            target=safe_path(ROOT,rel)
            if any(p.is_symlink() for p in [target,*target.parents] if p!=ROOT and p.is_relative_to(ROOT)): raise ValueError(f'Symbolic link in framework: {rel}')
            if sha(target) != digest:
                errors.append(f'Changed: {rel}')
        except (OSError, ValueError) as e:
            errors.append(str(e))
    errors.extend('Unexpected symbolic link: '+p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_symlink() and not any(x in {'.git','__pycache__'} for x in p.relative_to(ROOT).parts))
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and not any(x in {'.git','__pycache__'} for x in p.relative_to(ROOT).parts)} - {'manifest.json'}
    errors.extend('Unlisted framework file: ' + p for p in sorted(actual - set(m['files'])))
    return errors


def policy_consistency(registry, schema):
    """Check machine-readable definitions that must agree across the package."""
    errors = []
    properties = schema['properties']
    phases = registry['phases']
    if phases != properties['phase']['enum'] or len(phases) != len(set(phases)):
        errors.append('Gate phases disagree with state schema or contain duplicates.')
    if set(registry['flags']) != set(properties['flags']['required']):
        errors.append('Gate flags disagree with state schema.')
    if set(TARGETS) != set(properties['target']['enum']) - {'unset'}:
        errors.append('Verifier targets disagree with state schema.')
    if set(TARGETS) != set(properties['verified_delivery']['enum']) - {'unverified'}:
        errors.append('Verified delivery labels disagree with verifier targets.')

    seen = set()
    for gate in registry['gates']:
        gate_id = gate['id']
        if gate_id in seen:
            errors.append(f'Duplicate gate ID: {gate_id}')
        seen.add(gate_id)
        if gate['phase'] not in phases or gate['method'] not in METHODS:
            errors.append(f'Invalid gate phase or evidence method: {gate_id}')
        if set(gate['triggers']) - registry['flags'].keys() or set(gate['targets']) - set(TARGETS):
            errors.append(f'Unknown gate trigger or target: {gate_id}')
    return errors


def fingerprint(project):
    project = project.resolve()
    h = hashlib.sha256()
    for base, dirs, files in os.walk(project, followlinks=False):
        here = Path(base)
        # Never read symlink targets; detect changes to the links themselves.
        for name in sorted(dirs + files):
            link = here/name
            if name not in EXCLUDED and link.is_symlink():
                h.update(link.relative_to(project).as_posix().encode() + b'\0link\0' + os.readlink(link).encode(errors='surrogateescape') + b'\n')
        dirs[:] = sorted(d for d in dirs if d not in EXCLUDED and not (here/d).is_symlink() and (here/d).resolve() != ROOT)
        for name in sorted(files):
            p = here/name
            if p.is_symlink() or not p.is_file() or p.resolve().is_relative_to(ROOT):
                continue
            if name == '.env' or (name.startswith('.env.') and name != '.env.example'):
                continue
            h.update(p.relative_to(project).as_posix().encode() + b'\0' + sha(p).encode() + b'\n')
    return h.hexdigest()


def initialise(project):
    p = state_path(project)
    if p.exists():
        raise ValueError('State already exists; refusing overwrite.')
    if not project.is_dir() or project.resolve().is_relative_to(ROOT):
        raise ValueError('Use a separate existing project directory.')
    s = dict(framework_version=VERSION, objective='', scope='', mode='unset', target='unset', risk='unset', risk_reason='', authority='', phase=PHASES[0], flags={f:{'value':None,'reason':''} for f in FLAGS}, criteria=[], decisions=[], issues=[], blockers=[], verified_delivery='unverified', records={}, history=[])
    save(p,s)
    return s


def validate(s, strict=False, context=False):
    if not isinstance(s, dict): return ['Invalid project state object.']
    errors=[]
    for key in ('decisions','issues','blockers'):
        if not isinstance(s.get(key),list): errors.append(f'Invalid {key} list.')
    if s.get('framework_version') != VERSION: errors.append('Framework version mismatch.')
    if s.get('phase') not in PHASES: errors.append('Invalid phase.')
    if not isinstance(s.get('flags'),dict) or set(s['flags']) != set(FLAGS):
        errors.append('Risk flag registry mismatch.')
    else:
        for k,v in s['flags'].items():
            if not isinstance(v,dict) or 'value' not in v or not isinstance(v.get('reason'),str) or (v.get('value') is not None and type(v.get('value')) is not bool): errors.append(f'Invalid flag: {k}')
            elif strict and (v.get('value') is None or not v['reason'].strip()): errors.append(f'Resolve flag and record rationale: {k}')
    if not isinstance(s.get('criteria'),list) or not isinstance(s.get('records'),dict) or not isinstance(s.get('history'),list):
        return errors+['Invalid criteria, records or history.']
    ids={g['id'] for g in REGISTRY['gates']}
    for c in s['criteria']:
        if not isinstance(c,dict): errors.append('Invalid criterion.'); continue
        id=c.get('id')
        if not isinstance(id,str) or not re.fullmatch(r'REQ-[A-Za-z0-9_-]+',id) or id in ids:
            errors.append(f'Invalid/duplicate criterion ID: {id}'); continue
        ids.add(id)
        if not isinstance(c.get('title'),str) or not c['title'].strip() or c.get('method') not in METHODS: errors.append(f'Criterion needs title/method: {id}')
        if 'mandatory' in c and type(c['mandatory']) is not bool: errors.append(f'Invalid mandatory field: {id}')
    if s.get('verified_delivery') not in ('unverified', *TARGETS): errors.append('Invalid verified delivery state.')
    if strict or context:
        for k in ('objective','scope','authority','risk_reason'):
            if not isinstance(s.get(k),str) or not s[k].strip(): errors.append(f'Missing {k}.')
        if s.get('mode') not in ('collaborative','autonomous'): errors.append('Select execution mode.')
        if s.get('target') not in TARGETS: errors.append('Select delivery target.')
        if s.get('risk') not in ('routine','standard','consequential','critical'): errors.append('Select risk level.')
    if strict:
        if not any(isinstance(c,dict) and c.get('mandatory',True) for c in s['criteria']): errors.append('Define at least one mandatory criterion.')
        if isinstance(s.get('flags'),dict):
            high=('sensitive_data','accounts_permissions','financial_consequence','high_impact')
            if any(isinstance(s['flags'].get(k),dict) and s['flags'][k].get('value') is True for k in high) and s.get('risk') not in ('consequential','critical'): errors.append('Sensitive/privileged/financial/high-impact boundary requires consequential or critical assurance.')
            if s.get('target') in ('release_candidate','launch_ready','live') and (not isinstance(s['flags'].get('release_operations'),dict) or s['flags']['release_operations'].get('value') is not True): errors.append('Release or live target activates release_operations.')
    return errors


def context_signature(s):
    keys=('objective','scope','mode','target','authority')
    return hashlib.sha256(json.dumps({k:s.get(k) for k in keys},sort_keys=True,ensure_ascii=False).encode()).hexdigest()


def risk_signature(s):
    keys=('risk','risk_reason','flags')
    return hashlib.sha256(json.dumps({k:s.get(k) for k in keys},sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def plan_signature(s):
    keys=('objective','scope','mode','target','risk','risk_reason','authority','flags','criteria')
    data=json.dumps({k:s.get(k) for k in keys},sort_keys=True,ensure_ascii=False)
    return hashlib.sha256(data.encode()).hexdigest()


def checks(s):
    result=[]
    for g in REGISTRY['gates']:
        active=not g['triggers'] or any(s['flags'].get(k,{}).get('value') is not False for k in g['triggers'])
        if g['id']=='REV-01' and s.get('risk') in ('consequential','critical'): active=True
        if g['id']=='REV-02' and s.get('risk')=='critical': active=True
        if g['targets'] and s.get('target') not in g['targets']: active=False
        if s.get('target')=='concept' and g['phase'] in ('Implementation','Verification'): active=False
        result.append(dict(g,active=active))
    for c in s['criteria']:
        result.append(dict(id=c['id'],title=c['title'],phase='Verification',method=c['method'],fresh=True,active=c.get('mandatory',True)))
    return result


def evidence_status(project,s,g,snap):
    if not g['active']: return 'not_applicable'
    r=s['records'].get(g['id'])
    if not r: return 'pending'
    if not isinstance(r,dict): return 'unverified'
    if r.get('status')!='passed': return r.get('status') if r.get('status') in STATUSES else 'unverified'
    if not isinstance(r.get('note'),str) or not r['note'].strip() or not isinstance(r.get('evidence'),list) or not r['evidence']: return 'unverified'
    if r.get('origin') not in ('manual','command'): return 'unverified'
    if r.get('context_signature')!=context_signature(s): return 'stale'
    if r.get('method')!=g['method'] or r.get('criterion')!=g['title']: return 'stale'
    if g['id'] in ('INIT-02','RES-01','RES-02') and r.get('risk_signature')!=risk_signature(s): return 'stale'
    for e in r['evidence']:
        try:
            path=safe_path(project,e['path'])
            if path.resolve()==state_path(project).resolve() or not path.stat().st_size or sha(path)!=e['sha256']: return 'stale'
        except (ValueError,OSError,KeyError,TypeError): return 'stale'
    if PHASES.index(g['phase']) >= PHASES.index('Planning') and r.get('plan_signature') != plan_signature(s): return 'stale'
    if g['fresh'] and r.get('snapshot')!=snap: return 'stale'
    if r.get('origin')=='command' and (g['method']!='automated_or_manual' or r.get('exit_code')!=0): return 'unverified'
    return 'passed'


def gate_status(project,s,phase):
    errors=validate(s,strict=PHASES.index(phase)>=PHASES.index('Planning'),context=True)
    if errors: return False,errors
    errors=integrity()
    if errors: return False,errors
    snap=fingerprint(project)
    missing=[]
    for g in checks(s):
        if PHASES.index(g['phase'])<=PHASES.index(phase):
            status=evidence_status(project,s,g,snap)
            if status not in ('passed','not_applicable'): missing.append(f"{g['id']}: {status} — {g['title']}")
    return not missing,missing


def recovery_summary(project, state):
    """Bounded resume pointer without copying potentially private project prose."""
    current_index = PHASES.index(state['phase'])
    snapshot = fingerprint(project)
    unresolved = []
    for gate in checks(state):
        if PHASES.index(gate['phase']) > current_index:
            continue
        status = evidence_status(project, state, gate, snapshot)
        if status not in ('passed', 'not_applicable'):
            unresolved.append({'id': gate['id'], 'status': status})

    summary = {
        'schema_version': 1,
        'source': 'local_state',
        'framework_version': VERSION,
        'state_path': '.engineering/state.json',
        'phase': state['phase'],
        'target': state['target'] if state['target'] in TARGETS else 'unset',
        'risk': state['risk'] if state['risk'] in ('routine','standard','consequential','critical') else 'unset',
        'blocker_count': len(state['blockers']),
        'unresolved_count': len(unresolved),
        'unresolved': [],
    }

    def render():
        return json.dumps(summary, ensure_ascii=True, separators=(',', ':')) + '\n'

    for item in unresolved[:5]:
        summary['unresolved'].append(item)
        if len(render()) > RECOVERY_MAX_BYTES:
            summary['unresolved'].pop()
            break
    return render()


def record(project,s,id,status,evidence,note,origin='manual',exit_code=None):
    g=next((g for g in checks(s) if g['id']==id and g['active']),None)
    if not g: raise ValueError(f'Unknown or inactive check: {id}')
    if status not in STATUSES or not note.strip(): raise ValueError('Valid status and substantive note required.')
    if status=='passed' and not evidence: raise ValueError('Pass requires evidence.')
    if origin=='command' and g['method']!='automated_or_manual': raise ValueError('This check requires judgement/authority.')
    ev=[]
    for rel in evidence:
        p=safe_path(project,rel)
        if p.resolve()==state_path(project).resolve() or not p.stat().st_size: raise ValueError('Empty or mutable-state evidence is invalid.')
        ev.append(dict(path=Path(rel).as_posix(),sha256=sha(p)))
    old=s['records'].get(id)
    r=dict(status=status,note=note,method=g['method'],criterion=g['title'],evidence=ev,snapshot=fingerprint(project) if g['fresh'] else None,origin=origin,time=now(),plan_signature=plan_signature(s),context_signature=context_signature(s),risk_signature=risk_signature(s))
    if exit_code is not None: r['exit_code']=exit_code
    s['records'][id]=r
    s['history'].append(dict(event='record',id=id,old=old,new_status=status,time=now()))
    save(state_path(project),s)


def run_command(project,s,id,command):
    g=next((g for g in checks(s) if g['id']==id and g['active']),None)
    if not g or g['method']!='automated_or_manual': raise ValueError('Only active automated_or_manual checks accept commands.')
    if not command: raise ValueError('Supply an authorised command after --.')
    before=fingerprint(project)
    state_before=sha(state_path(project))
    dest=project/'.engineering/evidence'
    if not dest.resolve().is_relative_to(project.resolve()) or dest.is_symlink(): raise ValueError('Unsafe evidence directory.')
    try:
        r=subprocess.run(command,cwd=project,capture_output=True,text=True,errors='replace',timeout=300,shell=False)
        code,output=r.returncode,r.stdout+'\n--- stderr ---\n'+r.stderr
    except subprocess.TimeoutExpired: code,output=124,'Timed out; result unverified.'
    except OSError as e: code,output=127,f'Could not execute: {e}'
    after=fingerprint(project)
    dest=project/'.engineering/evidence'
    if not dest.resolve().is_relative_to(project.resolve()) or dest.is_symlink(): raise ValueError('Unsafe evidence directory.')
    dest.mkdir(parents=True,exist_ok=True)
    p=dest/f'{id}-{uuid.uuid4().hex[:12]}.log'
    p.write_text(f'Time: {now()}\nCommand: {json.dumps(command)}\nExit: {code}\nSnapshot before: {before}\nSnapshot after: {after}\n\n{output}',encoding='utf-8')
    if integrity():
        raise ValueError(f'Framework changed during command; result retained at {p.relative_to(project)} but not attached.')
    if sha(state_path(project))!=state_before:
        raise ValueError(f'State changed during command; result retained at {p.relative_to(project)} but not attached. Reconcile and rerun.')
    status='passed' if code==0 and before==after else ('unverified' if code in (124,127) or before!=after else 'failed')
    note='Command result only; inspect test relevance and coverage. '+('Source changed during command; rerun.' if before!=after else f'Exit {code}.')
    record(project,s,id,status,[p.relative_to(project).as_posix()],note,'command',code)
    print(f'{id}: {status}; evidence {p.relative_to(project)}')
    return 0 if status=='passed' else 1


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest='action',required=True)
    sub.add_parser('integrity')
    sub.add_parser('lint-conflicts')
    prefix = sub.add_parser('stable-prefix')
    prefix.add_argument('--against', type=Path, help='Require an exact match with the saved prefix.')
    benchmark = sub.add_parser('benchmark')
    benchmark.add_argument('--encoding', choices=['cl100k_base','o200k_base'], default='o200k_base')
    benchmark.add_argument('--root', type=Path, default=ROOT)
    assessor = sub.add_parser('grade')
    assessor.add_argument('assessment', type=Path)
    assessor.add_argument('--project', type=Path, default=Path.cwd())
    for action in ('init','status','recovery','check','advance','reopen','record','run','preflight'):
        a=sub.add_parser(action)
        a.add_argument('--project',type=Path,default=Path.cwd())
        if action=='recovery': a.add_argument('--handoff', type=Path)
        if action in ('check','reopen'): a.add_argument('--phase',choices=PHASES,required=action=='reopen')
        if action=='reopen': a.add_argument('--reason',required=True)
        if action in ('record','run'): a.add_argument('--id',required=True)
        if action=='record':
            a.add_argument('--status',choices=STATUSES,required=True)
            a.add_argument('--evidence',action='append',default=[])
            a.add_argument('--note',required=True)
        if action=='run': a.add_argument('command',nargs=argparse.REMAINDER)
    args=p.parse_args(argv)
    try:
        if args.action=='integrity':
            errors=integrity(); print('\n'.join(errors) if errors else f'Framework integrity passed: {VERSION} (local manifest only).'); return int(bool(errors))
        if args.action in ('lint-conflicts','stable-prefix','benchmark','grade') or (args.action=='recovery' and args.handoff):
            errors = integrity()
            if errors:
                raise ValueError('; '.join(errors))
            if args.action=='stable-prefix':
                data = b'\n'.join((ROOT/path).read_bytes() for path in PREFIX_FILES)
                if args.against is not None and args.against.read_bytes() != data:
                    raise ValueError('Saved prefix differs from the pinned framework block.')
                sys.stdout.buffer.write(data)
                return 0
            if args.action=='benchmark':
                return subprocess.call([sys.executable, str(ROOT/'11-CLI/Benchmarks/measure_context.py'),
                                        '--encoding', args.encoding, '--root', str(args.root)])
            import v4_checks
            if args.action=='lint-conflicts':
                errors = policy_consistency(REGISTRY, load(ROOT/'06-Verification/Schemas/state.schema.json'))
                findings = errors + v4_checks.lint_conflicts(ROOT)
                print('\n'.join(findings) if findings else 'No conflicts found in structured policy or explicit directive patterns.')
                return int(bool(findings))
            if args.action=='recovery':
                handoff = load(args.handoff)
                payload = v4_checks.bounded_handoff(handoff)
                expected = hashlib.sha256(b'\n'.join((ROOT/path).read_bytes() for path in PREFIX_FILES)).hexdigest()
                if handoff['cache_prefix_hash'] != expected:
                    raise ValueError('Handoff core prefix hash differs from the pinned framework block.')
                sys.stdout.buffer.write(payload.encode('utf-8'))
                return 0
            project = args.project.resolve()
            if not project.is_dir() or project.is_relative_to(ROOT):
                raise ValueError('Use a separate existing project directory.')
            findings = v4_checks.grade(load(args.assessment), project, safe_path, sha)
            print('Evidence and recorded checks: '+('NEEDS REVIEW' if findings else 'CONSISTENT'))
            if findings: print('\n'.join(findings))
            print('The verifier does not certify comprehension, release readiness or intent correctness.')
            return int(bool(findings))
        project=args.project.resolve()
        if args.action=='init':
            if integrity(): raise ValueError('Framework integrity failed.')
            initialise(project); print('Created .engineering/state.json; populate scope, risk flags and criteria.'); return 0
        if not project.is_dir() or project.is_relative_to(ROOT): raise ValueError('Use a separate existing project directory.')
        errors=integrity()
        if errors: raise ValueError('; '.join(errors))
        s=load(state_path(project)); errors=validate(s)
        if errors: raise ValueError('; '.join(errors))
        if args.action=='recovery':
            sys.stdout.buffer.write(recovery_summary(project, s).encode('ascii'))
            return 0
        if args.action=='status':
            snap=fingerprint(project)
            print(f"Phase: {s['phase']} | Target: {s['target']} | Risk: {s['risk']}")
            for g in checks(s): print(f"{g['id']:10} {evidence_status(project,s,g,snap):15} {g['title']}")
            print('Recorded delivery label: '+s['verified_delivery']+' (not a certification).')
            if s['verified_delivery']!='unverified':
                ok,_=gate_status(project,s,'Release' if s['verified_delivery']=='live' else 'Completion')
                if not ok or s['verified_delivery']!=s['target']: print('WARNING: recorded delivery label is not supported by current target/gates; reassess.')
            print('Recorded evidence status, not independent certification.'); return 0
        if args.action=='record':
            record(project,s,args.id,args.status,args.evidence,args.note); print(f'Recorded {args.id}: {args.status} (manual).'); return 0
        if args.action=='preflight':
            if s.get('target')!='live': raise ValueError('Preflight is only for a live target.')
            ok,missing=gate_status(project,s,'Completion')
            g=next(g for g in checks(s) if g['id']=='REL-01')
            status=evidence_status(project,s,g,fingerprint(project))
            if status!='passed': missing.append(f'REL-01: {status}')
            print('PRE-RELEASE: '+('PASSED (recorded evidence only)' if ok and status=='passed' else 'BLOCKED'))
            if missing: print('\n'.join(missing))
            return int(not(ok and status=='passed'))
        if args.action=='run': return run_command(project,s,args.id,args.command[1:] if args.command[:1]==['--'] else args.command)
        if args.action=='reopen':
            if not args.reason.strip(): raise ValueError('Reopen needs reason.')
            if PHASES.index(args.phase)>PHASES.index(s['phase']): raise ValueError('Reopen cannot move forward; use advance after satisfying gates.')
            # Clear retired/unknown criteria as well: never revive records removed from scope.
            known={g['id']:g for g in checks(s)}
            old={id:s['records'].pop(id) for id in list(s['records']) if id not in known or PHASES.index(known[id]['phase'])>=PHASES.index(args.phase)}
            s['history'].append(dict(event='reopen',phase=args.phase,reason=args.reason,old_records=old,time=now(),prefix_recheck_required=True))
            s['phase']=args.phase; s['verified_delivery']='unverified'; save(state_path(project),s); print(f'Reopened {args.phase} and later checks.'); return 0
        phase=args.phase if args.action=='check' and args.phase else s['phase']
        ok,missing=gate_status(project,s,phase)
        print(f'{phase}: '+('PASSED (recorded evidence only)' if ok else 'BLOCKED'))
        if missing: print('\n'.join(missing))
        if not ok: return 1
        if args.action=='advance':
            if phase=='Release' or (phase=='Completion' and s['target']!='live'):
                print('Final applicable phase checked; accountable assessment still required.'); return 0
            nxt=PHASES[PHASES.index(phase)+1]
            s['phase']=nxt; s['history'].append(dict(event='advance',time=now(),previous=phase,next=nxt)); save(state_path(project),s)
            print(f'Next phase: {nxt}\n'+(ROOT/'02-Workflow'/f'{nxt}.md').read_text(encoding='utf-8'))
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        print(f'ERROR: {e}',file=sys.stderr); return 2


if __name__=='__main__': sys.exit(main())
