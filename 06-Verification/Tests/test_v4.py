import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
VERIFIER = ROOT / '06-Verification/Checks/verify.py'
SPEC = importlib.util.spec_from_file_location('aas_v4_checks', VERIFIER.with_name('v4_checks.py'))
CHECKS = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKS)


class V4Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)

    def invoke(self, *args):
        return subprocess.run([sys.executable, str(VERIFIER), *args], capture_output=True)

    def test_linter_flags_explicit_conflict_and_skips_examples(self):
        core = self.project / '01-Core'
        core.mkdir()
        (core/'Rules.md').write_text('Agent MUST check output.\nAgent NEVER check output.\n~~~md\nAgent ALWAYS delete logs.\nAgent NEVER delete logs.\n~~~\n', encoding='utf-8')
        self.assertEqual(CHECKS.lint_conflicts(self.project), [
            '01-Core/Rules.md:1 and 01-Core/Rules.md:2: opposite directives for agent / check output'
        ])

    def test_linter_detects_divergent_explicit_definitions(self):
        core = self.project / '01-Core'
        core.mkdir()
        (core/'Definitions.md').write_text('Definition of delivery: locally checked.\nDefinition of delivery: deployed.\n', encoding='utf-8')
        result = CHECKS.lint_conflicts(self.project)
        self.assertEqual(len(result), 1)
        self.assertIn('divergent explicit definitions of delivery', result[0])

    def test_stable_prefix_and_bounded_handoff(self):
        result = self.invoke('stable-prefix')
        self.assertEqual(result.returncode, 0, result.stderr)
        file = self.project/'prefix'
        file.write_bytes(result.stdout)
        self.assertEqual(self.invoke('stable-prefix','--against',str(file)).returncode,0)
        file.write_bytes(result.stdout + b'changed')
        self.assertEqual(self.invoke('stable-prefix','--against',str(file)).returncode,2)
        item = dict(version='4.0',profile='standard',source='recovered',task='Fix local validation',
                    intent_confidence='high',clarifications=[],subgoals=[],design_read=None,
                    open_questions=[],cache_prefix_hash=hashlib.sha256(result.stdout).hexdigest())
        handoff = self.project/'handoff.json'
        handoff.write_text(json.dumps(item),encoding='utf-8')
        checked = self.invoke('recovery','--handoff',str(handoff))
        self.assertEqual(checked.returncode,0,checked.stderr)
        self.assertEqual(json.loads(checked.stdout),item)
        item['cache_prefix_hash']='0'*64
        handoff.write_text(json.dumps(item),encoding='utf-8')
        self.assertEqual(self.invoke('recovery','--handoff',str(handoff)).returncode,2)

    def test_grade_detects_evidence_and_dependency_regressions(self):
        evidence = self.project/'test.txt'
        evidence.write_bytes(b'acceptance check passed')
        refs = [{'path':evidence.name,'sha256':hashlib.sha256(evidence.read_bytes()).hexdigest()}]
        record = {
            'schema':'4.0','profile':'standard','intent':{'restatement':'Fix validation','confidence':'high'},
            'subgoals':[{'id':'g1','depends_on':[],'exit_condition':'Reject blank value','status':'done','evidence':refs,'checked_at':'midflight'}],
            'checks': {
                'completion':{'status':'pass','evidence':refs},
                'compliance':{'status':'pass','evidence':refs},
                'alignment':{'status':'aligned','evidence':refs},
                'craft':{'status':'not_applicable'},
            },
        }
        assessment = self.project/'assessment.json'
        assessment.write_text(json.dumps(record),encoding='utf-8')
        valid = self.invoke('grade',str(assessment),'--project',str(self.project))
        self.assertEqual(valid.returncode,0,valid.stderr)
        self.assertIn(b'does not certify',valid.stdout)
        evidence.write_bytes(b'changed since recorded')
        record['subgoals'][0]['depends_on']=['g1']
        assessment.write_text(json.dumps(record),encoding='utf-8')
        invalid = self.invoke('grade',str(assessment),'--project',str(self.project))
        self.assertEqual(invalid.returncode,1,invalid.stderr)
        self.assertIn(b'dependency cycle',invalid.stdout)
        self.assertIn(b'completion: current',invalid.stdout)
