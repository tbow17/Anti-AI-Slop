"""Validate portable package links, entry points, indexes, and install failure paths."""
import copy
import importlib.util
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[2]
CLI=ROOT/'11-CLI/Commands/anti_ai_slop.py'

class PackageTests(unittest.TestCase):
    def test_explicit_markdown_links(self):
        for p in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
                if link.startswith(('http://','https://','mailto:','#')): continue
                target=link.split('#',1)[0].strip('<>')
                if target:
                    resolved=(p.parent/target).resolve()
                    self.assertTrue(resolved.is_relative_to(ROOT) and resolved.exists(),(p,link))

    def test_skill_package_entry(self):
        text=(ROOT/'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\nname: anti-ai-slop\n'))
        self.assertIn('description:',text.split('---',2)[1]);self.assertTrue((ROOT/'START_HERE.md').is_file())
        self.assertTrue((ROOT/'01-Core/Mandatory-Rules.md').is_file())
        self.assertNotIn('allowed-tools:',text.split('---',2)[1])

    def test_gate_phase_schema_consistency(self):
        gates=json.loads((ROOT/'06-Verification/Gates/gates.json').read_text()); schema=json.loads((ROOT/'06-Verification/Schemas/state.schema.json').read_text())
        self.assertEqual(gates['phases'],schema['properties']['phase']['enum'])
        self.assertEqual(set(gates['flags']),set(schema['properties']['flags']['required']))
        self.assertEqual(len({x['id'] for x in gates['gates']}),len(gates['gates']))
        for gate in gates['gates']:
            self.assertTrue(set(gate['triggers'])<=set(gates['flags'])); self.assertIn(gate['phase'],gates['phases'])
        for phase in gates['phases']:
            self.assertTrue((ROOT/'02-Workflow'/f'{phase}.md').read_text().strip().endswith('**END OF PHASE CARD**'))

    def test_policy_consistency_detects_conflicting_structured_definitions(self):
        spec=importlib.util.spec_from_file_location('policy_verifier',ROOT/'06-Verification/Checks/verify.py')
        verifier=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(verifier)
        schema=json.loads((ROOT/'06-Verification/Schemas/state.schema.json').read_text(encoding='utf-8'))
        self.assertEqual(verifier.policy_consistency(verifier.REGISTRY,schema),[])
        registry=copy.deepcopy(verifier.REGISTRY)
        registry['gates'].append(dict(registry['gates'][0],targets=['unrecognised']))
        schema['properties']['verified_delivery']['enum'].remove('live')
        errors=verifier.policy_consistency(registry,schema)
        self.assertTrue(any('delivery labels' in error for error in errors))
        self.assertTrue(any('Duplicate gate ID' in error for error in errors))
        self.assertTrue(any('Unknown gate trigger or target' in error for error in errors))

    def test_svg_assets_parse(self):
        files=list((ROOT/'08-Frontend-Library').rglob('*.svg'))
        self.assertGreater(len(files),0)
        for path in files:
            self.assertEqual(ET.parse(path).getroot().tag,'{http://www.w3.org/2000/svg}svg',path)

    def test_installed_copy_tamper_and_missing_file_detected(self):
        with tempfile.TemporaryDirectory(prefix='aas package test ') as d:
            dest=Path(d)/'anti-ai-slop'; r=subprocess.run([sys.executable,str(CLI),'install','--destination',str(dest)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0,r.stderr)
            installed=dest/'11-CLI/Commands/anti_ai_slop.py'
            def call(*args): return subprocess.run([sys.executable,str(installed),*args],capture_output=True,text=True)
            self.assertEqual(call('doctor').returncode,0)
            self.assertEqual(call('find','button','--json').returncode,0)
            card=dest/'01-Core/Mandatory-Rules.md';card.write_text('tampered',encoding='utf-8')
            self.assertNotEqual(call('doctor').returncode,0)
            self.assertNotEqual(call('find','button').returncode,0)
            self.assertNotEqual(call('find','button','--compact').returncode,0)
            project=Path(d)/'project';project.mkdir()
            self.assertNotEqual(call('init','--project',str(project)).returncode,0)
            self.assertFalse((project/'.engineering/state.json').exists())
            card.unlink(); self.assertNotEqual(call('doctor').returncode,0)

    def test_index_validation_rejects_missing_metadata_and_path_escape(self):
        spec=importlib.util.spec_from_file_location('audit_search',ROOT/'09-Resource-Router/Search/search.py')
        m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        with tempfile.TemporaryDirectory() as d:
            m.ROOT=Path(d);m.INDEXES=[('bank','index.json')];(m.ROOT/'bank').mkdir()
            f=m.ROOT/'bank/index.json';f.write_text('[{"id":"bad"}]')
            with self.assertRaises(ValueError):m.entries()
            e=dict(id='bad',name='Example',category='skill',purpose='Example',status='draft',limitations='None',source='local',licence='Owner-controlled',tags=['test'],path='../../outside.md')
            f.write_text(json.dumps([e]))
            with self.assertRaises(ValueError):m.entries()

    def test_skill_metadata_and_portable_filenames(self):
        text=(ROOT/'SKILL.md').read_text(encoding='utf-8'); desc=text.split('description: ',1)[1].splitlines()[0]
        self.assertLessEqual(len(desc),200); self.assertLessEqual(len(text.splitlines()),500)
        paths=[p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and '__pycache__' not in p.parts]
        self.assertEqual(len(paths),len({p.casefold() for p in paths}))
        for path in paths:
            for part in path.split('/'):
                self.assertFalse(re.search(r'[<>:"|?*\\]|[. ]$',part),path)
                self.assertNotIn(part.split('.')[0].upper(),{'CON','PRN','AUX','NUL',*(f'COM{i}' for i in range(1,10)),*(f'LPT{i}' for i in range(1,10))})

    def test_no_standalone_frontend(self):
        self.assertFalse((ROOT/'08-Frontend-Library/Gallery.html').exists())
        self.assertFalse((ROOT/'index.html').exists())
        self.assertIn('non-visual work, skip', (ROOT/'02-Workflow/Design.md').read_text())

    def test_update_fresh_copy_and_preserve_old(self):
        with tempfile.TemporaryDirectory() as d:
            old=Path(d)/'old'; old.mkdir(); marker=old/'existing'; marker.write_text('keep')
            new=Path(d)/'new'; r=subprocess.run([sys.executable,str(CLI),'update','--destination',str(new)],capture_output=True,text=True)
            self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(marker.read_text(),'keep'); self.assertTrue((new/'SKILL.md').is_file())

if __name__=='__main__': unittest.main()
