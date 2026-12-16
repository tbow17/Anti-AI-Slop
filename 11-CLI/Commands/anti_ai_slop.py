#!/usr/bin/env python3
"""Portable, optional local CLI. Does not modify agent settings or access the network."""
import argparse, importlib.util, json, shutil, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
VERIFIER=ROOT/'06-Verification/Checks/verify.py'

def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

def check_integrity():
    verifier=module('aas_verify',VERIFIER)
    errors=verifier.integrity()
    if errors: raise ValueError('; '.join(errors))
    return verifier


def resource_index():
    return module('aas_search',ROOT/'09-Resource-Router/Search/search.py')


def check_package():
    verifier = check_integrity()
    schema = verifier.load(ROOT/'06-Verification/Schemas/state.schema.json')
    errors = verifier.policy_consistency(verifier.REGISTRY, schema)
    if errors:
        raise ValueError('; '.join(errors))
    return resource_index().entries()

def install(destination):
    dest=destination.expanduser().resolve()
    if dest.exists() or dest.is_relative_to(ROOT) or ROOT.is_relative_to(dest):
        raise ValueError('Choose a fresh destination outside the source package; no overwrite.')
    if destination.is_symlink(): raise ValueError('Destination is a symbolic link.')
    check_package()
    manifest=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
    # Copy only inventoried files; no hidden project records, caches or symlinks.
    dest.mkdir(parents=True,exist_ok=False)
    for rel in [*manifest['files'],'manifest.json']:
        src=ROOT/rel
        if src.is_symlink() or not src.resolve().is_relative_to(ROOT): raise ValueError('Unsafe source path: '+rel)
        target=dest/rel; target.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(src,target)
    check=subprocess.run([sys.executable,str(dest/'06-Verification/Checks/verify.py'),'integrity'],capture_output=True,text=True)
    if check.returncode: raise ValueError('Copy failed integrity: '+check.stdout+check.stderr)
    print(f'Copied {dest}. Enable or select this location in your host manually; no settings changed.')

def main(argv=None):
    args=list(sys.argv[1:] if argv is None else argv)
    forward={'init':'init','status':'status','recovery':'recovery','verify':'check','advance':'advance','record':'record','run':'run','reopen':'reopen','preflight':'preflight','stable-prefix':'stable-prefix','benchmark':'benchmark','lint-conflicts':'lint-conflicts','grade':'grade'}
    if args and args[0] in forward:
        return subprocess.call([sys.executable,str(VERIFIER),forward[args[0]],*args[1:]])
    p=argparse.ArgumentParser(description=__doc__,epilog='Verifier commands: '+', '.join(forward)+'. Run each with --help.')
    sub=p.add_subparsers(dest='action',required=True)
    find=sub.add_parser('find')
    find.add_argument('query')
    find.add_argument('--category',choices=['skill','component','asset','website','external-project','template'])
    find.add_argument('--limit',type=int,default=5)
    output=find.add_mutually_exclusive_group()
    output.add_argument('--json',action='store_true')
    output.add_argument('--compact',action='store_true',help='One line per result with its ID, name, status and route.')
    sub.add_parser('doctor'); sub.add_parser('version'); sub.add_parser('uninstall')
    for action in ('install','update'):
        a=sub.add_parser(action); a.add_argument('--destination',type=Path,required=True)
    a=p.parse_args(args)
    try:
        if a.action=='find':
            check_integrity()
            hits=resource_index().search(a.query,a.category,a.limit)
            if a.json: print(json.dumps(hits,indent=2,ensure_ascii=False))
            elif not hits: print('No metadata match. Refine the query; consult applicable standards and primary sources.')
            elif a.compact:
                for hit in hits:
                    route=hit.get('path',hit['source'])
                    print(f"{hit['id']} | {hit['name']} | {hit['status']} | {route}")
            else:
                for x in hits: print(f"{x['id']} | {x['name']} | {x['status']}\n  {x['purpose']}\n  {x.get('path',x.get('source',''))}")
                print('Search leads only; inspect scope, provenance, licence and limitations before adoption.')
        elif a.action=='doctor': print(f"Package integrity and {len(check_package())} indexed entries checked. Host compatibility and agent compliance are unverified.")
        elif a.action=='version': print((ROOT/'VERSION').read_text().strip())
        elif a.action=='uninstall': print('Disable/remove the skill in your host. If installed locally, review and remove only the chosen framework copy manually. No files deleted.')
        else: install(a.destination)
        return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as e:
        print('ERROR: '+str(e),file=sys.stderr); return 2
if __name__=='__main__': sys.exit(main())
