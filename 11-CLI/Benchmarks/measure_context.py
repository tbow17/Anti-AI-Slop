"""Measure file payloads with an optional tokenizer. No model calls."""
import argparse
from importlib.metadata import version
import json
from pathlib import Path

FULL_STARTUP = (
    'SKILL.md', 'START_HERE.md', 'VERSION',
    '01-Core/Mandatory-Rules.md', '01-Core/Instruction-Priority.md',
    '01-Core/Execution-Modes.md', '01-Core/Decision-Authority.md',
    '01-Core/Applicability.md', '01-Core/Compliance.md',
)


def measure(root, encoding):
    import tiktoken
    tokenizer = tiktoken.get_encoding(encoding)

    def count(text):
        return len(tokenizer.encode_ordinary(text))

    def payload(paths):
        texts = [(root / path).read_text(encoding='utf-8') for path in paths]
        return {'bytes': sum(len(text.encode('utf-8')) for text in texts),
                'tokens': sum(count(text) for text in texts)}

    registry = json.loads((root / '06-Verification/Gates/gates.json').read_text(encoding='utf-8'))
    phase_cards = {name: payload([f'02-Workflow/{name}.md']) for name in registry['phases']}
    gate_status_tokens = {
        gate['id']: {
            status: count(f"{gate['id']:10} {status:15} {gate['title']}\n")
            for status in ('pending', 'passed', 'stale')
        }
        for gate in registry['gates']
    }
    startup = payload(FULL_STARTUP)
    design_paths = sorted(p.relative_to(root).as_posix() for p in (root/'05-Design-System').rglob('*') if p.is_file())
    core_paths = ['START_HERE.md', *sorted(p.relative_to(root).as_posix() for p in (root/'01-Core').glob('*.md'))]
    result = {
        'encoding': encoding,
        'tokenizer_version': version('tiktoken'),
        'entry': payload(['SKILL.md']),
        'start_and_all_core': payload(core_paths),
        'design_system_all_files': payload(design_paths),
        'full_startup': startup,
        'phase_cards': phase_cards,
        'full_startup_and_all_phase_cards': {
            unit: startup[unit] + sum(card[unit] for card in phase_cards.values())
            for unit in ('bytes', 'tokens')
        },
        'representative_gate_status_tokens': gate_status_tokens,
    }
    for key, path in (
        ('standalone', 'standalone/anti-ai-slop/SKILL.md'),
        ('standalone_audit', 'standalone/anti-slop-audit/SKILL.md'),
    ):
        if (root / path).is_file():
            result[key] = payload([path])
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--encoding', default='o200k_base')
    args = parser.parse_args()
    try:
        result = measure(args.root, args.encoding)
    except ModuleNotFoundError as error:
        parser.exit(2, f'Optional tokenizer unavailable: {error}. Use an environment with tiktoken.\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
