import importlib.util, json, subprocess, sys, tempfile, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
CLI=ROOT/'11-CLI/Commands/anti_ai_slop.py'
S=importlib.util.spec_from_file_location('resource_search',ROOT/'09-Resource-Router/Search/search.py'); m=importlib.util.module_from_spec(S); S.loader.exec_module(m)
class RouterTests(unittest.TestCase):
    def cli(self,*args): return subprocess.run([sys.executable,str(CLI),*args],capture_output=True,text=True)
    def test_index(self):
        es=m.entries(); self.assertGreaterEqual(len(es),70); self.assertEqual(len({e['id'] for e in es}),len(es))
    def test_button(self): self.assertEqual(m.search('primary action button',category='component')[0]['id'],'UI-BTN-01')
    def test_security(self): self.assertTrue(any('OWASP' in e['name'] or 'Threat' in e['name'] for e in m.search('security threat')))
    def test_limit(self): self.assertEqual(len(m.search('UI',limit=3)),3)
    def test_no_hit(self): self.assertEqual(m.search('zzzznotathing'),[])
    def test_category(self): self.assertTrue(all(e['category']=='asset' for e in m.search('icon',category='asset')))
    def test_json(self): self.assertEqual(self.cli('find','button','--json').returncode,0); self.assertTrue(json.loads(self.cli('find','button','--json').stdout))
    def test_compact_preserves_rank_and_routes_with_less_output(self):
        args=('find','button','--limit','3')
        compact=self.cli(*args,'--compact')
        self.assertEqual(compact.returncode,0,compact.stderr)
        hits=json.loads(self.cli(*args,'--json').stdout)
        expected=[f"{hit['id']} | {hit['name']} | {hit['status']} | {hit.get('path',hit['source'])}" for hit in hits]
        self.assertEqual(compact.stdout.splitlines(),expected)
        self.assertLess(len(compact.stdout),len(self.cli(*args).stdout))
        self.assertEqual(self.cli(*args,'--compact','--json').returncode,2)

    def test_invalid_limit(self): self.assertNotEqual(self.cli('find','button','--limit','100').returncode,0)
    def test_stable_prefix_matches_pinned_files_exactly(self):
        paths=('VERSION','01-Core/Instruction-Priority.md','01-Core/Mandatory-Rules.md')
        expected=b'\n'.join((ROOT/path).read_bytes() for path in paths)
        result=subprocess.run([sys.executable,str(CLI),'stable-prefix'],capture_output=True)
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(result.stdout,expected)

    def test_doctor(self): self.assertEqual(self.cli('doctor').returncode,0)
    def test_install_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            dst=Path(d)/'anti-ai-slop'; result=self.cli('install','--destination',str(dst)); self.assertEqual(result.returncode,0,result.stderr); self.assertTrue((dst/'SKILL.md').exists())
            marker=dst/'user.txt'; marker.write_text('keep'); self.assertNotEqual(self.cli('install','--destination',str(dst)).returncode,0); self.assertEqual(marker.read_text(),'keep')
    def test_uninstall_is_advisory(self): self.assertIn('No files deleted',self.cli('uninstall').stdout)

    def test_owner_routing(self):
        for q, expected in [('landing hero concise text','Content and first impression'),('brand logo wordmark','Brand identity and wordmark exploration'),('motion playback interruption','Motion playback and interruption'),('connected page section flow','Connected page and section flow')]:
            self.assertTrue(any(expected==e['name'] for e in m.search(q,limit=10)), (q,m.search(q,limit=10)))
    def test_no_resource_escapes_root(self):
        for e in m.entries():
            if 'path' in e: self.assertTrue((ROOT/e['path']).resolve().is_relative_to(ROOT.resolve()))

    def test_craft_effect_routes(self):
        names = ["3D tilt","Number pop-in","Text state swaps","Confetti burst","Gooey plus reveal","Icon swap","Success check","Avatar group hover","Card stack hover","Error state shake","Input clear with dissolve","Skeleton loader and reveal","Text reveal","Shimmer text","Organic shimmer","Dropdown menu morph","Toast open/close","Like button","Learn more hover","Checkbox check"]
        for i,name in enumerate(names,1):
            expected = f'UI-CRAFT-{i:02d}'
            self.assertTrue(any(e['id']==expected for e in m.search(name,category='component')), name)

    def test_motion_external_resource_routes(self):
        names = ["Lemo Opuscar","Manim","PixelFX","librosa","Video ShotCraft","Blender MCP","React Three Rapier"]
        for i,name in enumerate(names,1):
            expected = f'REF-MOTION-{i:02d}'
            self.assertTrue(any(e['id']==expected for e in m.search(name,category='external-project')), name)
