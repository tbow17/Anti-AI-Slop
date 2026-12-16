import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('verify', ROOT / '06-Verification/Checks/verify.py')
v = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v)


class GateTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.p = Path(self.temp.name).resolve()
        self.s = v.initialise(self.p)
        self.s.update(objective='Example', scope='Local test', mode='autonomous', target='development_complete', risk='routine', risk_reason='Local reversible change', authority='Local test only')
        for f in self.s['flags'].values():
            f.update(value=False, reason='Absent in sample')
        self.s['criteria'] = [{'id': 'REQ-01', 'title': 'Example criterion', 'method': 'automated_or_manual'}]
        v.save(v.state_path(self.p), self.s)
        self.e = '.engineering/evidence/record.txt'
        path = self.p / self.e
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('Example test fixture; not real project evidence.')
        (self.p / 'source.txt').write_text('a')

    def mark(self, id):
        v.record(self.p, self.s, id, 'passed', [self.e], 'Fixture assertion')

    def status(self, id):
        g = next(g for g in v.checks(self.s) if g['id'] == id)
        return v.evidence_status(self.p, self.s, g, v.fingerprint(self.p))

    def test_recovery_reports_current_unresolved_gate_without_private_text(self):
        self.s['phase'] = 'Verification'
        self.s['blockers'] = ['Private blocker text']
        self.mark('REQ-01')
        (self.p / 'source.txt').write_text('changed')
        for gate in v.checks(self.s):
            if gate['active'] and gate['id'] != 'REQ-01' and gate['phase'] != 'Release':
                self.mark(gate['id'])
        state_before = v.state_path(self.p).read_bytes()
        text = v.recovery_summary(self.p, self.s)
        summary = json.loads(text)
        self.assertEqual(summary['source'], 'local_state')
        self.assertEqual(summary['blocker_count'], 1)
        self.assertEqual(summary['unresolved'], [{'id':'REQ-01','status':'stale'}])
        self.assertNotIn('Private blocker text', text)
        self.assertEqual(v.state_path(self.p).read_bytes(), state_before)

    def test_recovery_keeps_counts_when_ids_exceed_the_output_budget(self):
        self.s['phase'] = 'Verification'
        self.s['criteria'] = [{'id':'REQ-' + 'x'*3000,'title':'Long ID','method':'manual'}]
        for gate in v.checks(self.s):
            if gate['active'] and not gate['id'].startswith('REQ-') and gate['phase'] != 'Release':
                self.mark(gate['id'])
        text = v.recovery_summary(self.p, self.s)
        summary = json.loads(text)
        self.assertLessEqual(len(text.encode('ascii')), 2048)
        self.assertEqual(summary['unresolved_count'], 1)
        self.assertEqual(summary['unresolved'], [])

    def test_manifest(self):
        self.assertEqual(v.integrity(), [])

    def test_initialisation_refuses_overwrite(self):
        with self.assertRaises(ValueError):
            v.initialise(self.p)

    def test_pending_blocks_gate(self):
        ok, missing = v.gate_status(self.p, self.s, 'Initialisation')
        self.assertFalse(ok)
        self.assertTrue(any('INIT-01' in m for m in missing))

    def test_gate_passes_only_after_records(self):
        self.mark('INIT-01'); self.mark('INIT-02')
        self.assertEqual(v.gate_status(self.p, self.s, 'Initialisation'), (True, []))

    def test_unknown_activates_requirements(self):
        self.s['flags']['visual_interface']['value'] = None
        self.assertEqual(self.status('DES-02'), 'pending')
        self.assertTrue(any('visual_interface' in x for x in v.validate(self.s, strict=True)))

    def test_false_trigger_inactive(self):
        self.assertEqual(self.status('DES-02'), 'not_applicable')
        with self.assertRaises(ValueError):
            self.mark('DES-02')

    def test_risk_cannot_be_averaged_away(self):
        self.s['flags']['financial_consequence']['value'] = True
        self.assertTrue(any('consequential' in x for x in v.validate(self.s, strict=True)))

    def test_pass_requires_evidence(self):
        with self.assertRaises(ValueError):
            v.record(self.p, self.s, 'INIT-01', 'passed', [], 'No evidence')

    def test_path_escape_rejected(self):
        with self.assertRaises(ValueError):
            v.record(self.p, self.s, 'INIT-01', 'passed', ['../outside'], 'Bad path')

    def test_evidence_modification_stales_record(self):
        self.mark('INIT-01')
        (self.p / self.e).write_text('changed')
        self.assertEqual(self.status('INIT-01'), 'stale')

    def test_source_edit_stales_verification(self):
        self.mark('REQ-01')
        self.assertEqual(self.status('REQ-01'), 'passed')
        (self.p / 'source.txt').write_text('b')
        self.assertEqual(self.status('REQ-01'), 'stale')

    def test_changed_criterion_stales_record(self):
        self.mark('REQ-01')
        self.s['criteria'][0]['title'] = 'Different expected result'
        self.assertEqual(self.status('REQ-01'), 'stale')

    def test_command_pass_and_failure(self):
        self.assertEqual(v.run_command(self.p, self.s, 'REQ-01', [sys.executable, '-c', 'print(42)']), 0)
        self.assertEqual(self.status('REQ-01'), 'passed')
        self.assertEqual(v.run_command(self.p, self.s, 'REQ-01', [sys.executable, '-c', 'raise SystemExit(3)']), 1)
        self.assertEqual(self.status('REQ-01'), 'failed')

    def test_command_cannot_self_approve_manual(self):
        with self.assertRaises(ValueError):
            v.run_command(self.p, self.s, 'INIT-01', [sys.executable, '-c', 'pass'])

    def test_scope_change_invalidates_plan(self):
        self.mark('PLAN-01')
        self.s['scope'] = 'Changed scope'
        self.assertEqual(self.status('PLAN-01'), 'stale')

    def test_preflight_requires_authority_and_prior_checks(self):
        self.s['target'] = 'live'
        self.s['flags']['release_operations'].update(value=True, reason='Live target')
        v.save(v.state_path(self.p), self.s)
        self.assertEqual(v.main(['preflight','--project',str(self.p)]), 1)

    def test_live_target_activates_release(self):
        self.s['target'] = 'live'
        self.assertEqual(self.status('REL-01'), 'pending')
        self.assertTrue(any('release_operations' in x for x in v.validate(self.s, strict=True)))

    def test_reopen_preserves_history_and_clears_records(self):
        self.s['phase'] = 'Review'
        self.mark('REQ-01')
        self.assertEqual(v.main(['reopen', '--project', str(self.p), '--phase', 'Verification', '--reason', 'Scope changed']), 0)
        updated = v.load(v.state_path(self.p))
        self.assertNotIn('REQ-01', updated['records'])
        self.assertIn('REQ-01', updated['history'][-1]['old_records'])

    def test_owner_ui_gate_requires_judgement(self):
        self.s['flags']['visual_interface'].update(value=True, reason='Rendered interface')
        self.assertEqual(self.status('TEST-UI-01'), 'pending')
        with self.assertRaises(ValueError): v.run_command(self.p,self.s,'TEST-UI-01',[sys.executable,'-c','pass'])
        self.mark('TEST-UI-01')
        self.assertEqual(self.status('TEST-UI-01'), 'passed')
        (self.p/'source.txt').write_text('changed')
        self.assertEqual(self.status('TEST-UI-01'), 'stale')
    def test_owner_ui_gate_not_for_nonvisual_work(self):
        self.assertEqual(self.status('TEST-UI-01'),'not_applicable')


    def test_blank_context_cannot_advance(self):
        self.s.update(objective='',scope='',authority='',mode='unset',target='unset')
        self.mark('INIT-01'); self.mark('INIT-02')
        ok, missing=v.gate_status(self.p,self.s,'Initialisation')
        self.assertFalse(ok); self.assertIn('Missing objective.',missing)

    def test_scope_change_stales_initial_and_research(self):
        self.mark('INIT-01'); self.mark('RES-01')
        self.s['scope']='New scope'
        self.assertEqual(self.status('INIT-01'),'stale')
        self.assertEqual(self.status('RES-01'),'stale')

    def test_forward_reopen_rejected(self):
        self.assertEqual(v.main(['reopen','--project',str(self.p),'--phase','Release','--reason','Invalid jump']),2)
        self.assertEqual(v.load(v.state_path(self.p))['phase'],'Initialisation')

    def test_build_evidence_stale_after_source_edit(self):
        self.mark('BUILD-01'); (self.p/'source.txt').write_text('b')
        self.assertEqual(self.status('BUILD-01'),'stale')

    def test_release_candidate_requires_release_flag(self):
        self.s['target']='release_candidate'
        self.assertTrue(any('release_operations' in x for x in v.validate(self.s,strict=True)))
        self.s['flags']['release_operations'].update(value=True,reason='Candidate')
        self.assertEqual(self.status('REV-01'),'pending')

    def test_malformed_records_fail_closed(self):
        self.mark('INIT-01'); self.s['records']['INIT-01']['evidence']=['not evidence']
        self.assertEqual(self.status('INIT-01'),'stale')
        self.s['records']['INIT-01']={'status':'not_applicable'}
        self.assertEqual(self.status('INIT-01'),'unverified')

    def test_state_change_during_command_not_overwritten(self):
        command=[sys.executable,'-c',"import json,pathlib;p=pathlib.Path('.engineering/state.json');s=json.loads(p.read_text());s['scope']='parallel update';p.write_text(json.dumps(s))"]
        with self.assertRaisesRegex(ValueError,'State changed during command'):
            v.run_command(self.p,self.s,'REQ-01',command)
        self.assertEqual(v.load(v.state_path(self.p))['scope'],'parallel update')
        self.assertTrue(list((self.p/'.engineering/evidence').glob('REQ-01-*.log')))

    def test_full_routine_lifecycle_and_resume(self):
        # Synthetic workflow fixtures; not evidence of actual product acceptance.
        for phase in v.PHASES[:-1]:
            self.s=v.load(v.state_path(self.p))
            self.assertEqual(self.s['phase'],phase)
            for g in v.checks(self.s):
                if g['phase']==phase and g['active']: self.mark(g['id'])
            self.assertEqual(v.main(['advance','--project',str(self.p)]),0)
        self.assertEqual(v.main(['check','--project',str(self.p),'--phase','Completion']),0)
        (self.p/'source.txt').write_text('edited after verification')
        self.assertEqual(v.main(['check','--project',str(self.p),'--phase','Completion']),1)

    def test_reopen_resets_delivery_label(self):
        self.s['phase']='Completion';self.s['verified_delivery']='development_complete';self.mark('DONE-01')
        self.assertEqual(v.main(['reopen','--project',str(self.p),'--phase','Verification','--reason','New change']),0)
        self.assertEqual(v.load(v.state_path(self.p))['verified_delivery'],'unverified')


    def test_risk_change_stales_research(self):
        self.mark('INIT-02'); self.mark('RES-01'); self.mark('RES-02')
        self.s['flags']['external_integration'].update(value=True,reason='New dependency')
        for id in ('INIT-02','RES-01','RES-02'): self.assertEqual(self.status(id),'stale')

    def test_risk_level_activates_review_without_flags(self):
        self.s['risk']='consequential'; self.assertEqual(self.status('REV-01'),'pending')
        self.s['risk']='critical'; self.assertEqual(self.status('REV-02'),'pending')

    def test_build_named_source_directory_is_not_excluded(self):
        (self.p/'build').mkdir(); p=self.p/'build/source.py'; p.write_text('x=1')
        self.mark('REQ-01'); p.write_text('x=2'); self.assertEqual(self.status('REQ-01'),'stale')

    @unittest.skipIf(sys.platform=='win32','Symlink creation requires Windows privileges; separate platform acceptance needed.')
    def test_symlink_evidence_rejected_and_link_change_stales(self):
        link=self.p/'link'; link.symlink_to(self.p/self.e)
        with self.assertRaises(ValueError): v.record(self.p,self.s,'INIT-01','passed',['link'],'Linked evidence')
        self.mark('REQ-01'); link.unlink(); link.symlink_to(self.p/'source.txt'); self.assertEqual(self.status('REQ-01'),'stale')

    def test_nonobject_state_and_missing_lists(self):
        self.assertTrue(v.validate([])); self.s.pop('blockers'); self.assertIn('Invalid blockers list.',v.validate(self.s))

    def test_reopen_clears_retired_criteria(self):
        self.s['phase']='Review'; self.mark('REQ-01'); self.s['criteria']=[]; v.save(v.state_path(self.p),self.s)
        self.assertEqual(v.main(['reopen','--project',str(self.p),'--phase','Verification','--reason','Retired criterion']),0)
        self.assertNotIn('REQ-01',v.load(v.state_path(self.p))['records'])

    def test_nonvisual_does_not_activate_ui_checks(self):
        for id in ('DES-02','TEST-02','TEST-UI-01'): self.assertEqual(self.status(id),'not_applicable')
        self.assertEqual(self.status('DES-01'),'pending')

if __name__ == '__main__':
    unittest.main()
