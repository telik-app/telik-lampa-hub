#!/usr/bin/env python3
"""Deterministic offline build; no third-party JS downloaded/executed."""
import argparse, hashlib, json, pathlib, subprocess, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    reg=json.loads((ROOT/'sources.json').read_text(encoding='utf-8'))
    assert reg['schema']==1
    parts=[(ROOT/'templates/telik_shell.js').read_bytes()]
    active=[]; ids=set(); skipped=[]
    for module in reg['modules']:
        ident=module['id']; assert ident not in ids and ident.replace('_','').replace('-','').isalnum()
        ids.add(ident)
        if not module.get('enabled',False): skipped.append(ident);continue
        path=(ROOT/module['path']).resolve()
        assert path.is_relative_to((ROOT/'modules').resolve())
        data=path.read_bytes();assert 0<len(data)<=256*1024
        digest=hashlib.sha256(data).hexdigest()
        assert module['sha256'] in ('AUTO_LOCAL',digest)
        assert b'<html' not in data.lower() and b'<!doctype' not in data.lower()
        with tempfile.NamedTemporaryFile(suffix='.js') as f:
            f.write(data);f.flush();subprocess.run(['node','--check',f.name],check=True)
        parts.append(b'\n/* module '+ident.encode('ascii')+b' */\ntry{\n'+data+b'\n}catch(e){window.TelikLampaHub.errors.push('+json.dumps(ident).encode()+b'+":"+String(e));}\n')
        active.append({'id':ident,'sha256':digest})
    output=b''.join(parts)
    with tempfile.NamedTemporaryFile(suffix='.js') as f:
        f.write(output);f.flush();subprocess.run(['node','--check',f.name],check=True)
    dist=ROOT/'dist';dist.mkdir(exist_ok=True)
    manifest={'schema':1,'version':'0.1.0-candidate','sha256':hashlib.sha256(output).hexdigest(),'file':'telik-lampa.js','modules':active,'skipped':skipped,'release_status':'candidate_not_device_verified'}
    if args.check:
        assert (dist/'telik-lampa.js').read_bytes()==output,'generated file differs'
        assert json.loads((dist/'manifest.json').read_text(encoding='utf-8'))==manifest,'manifest differs'
    else:
        (dist/'telik-lampa.js').write_bytes(output)
        (dist/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('OK',manifest['version'],manifest['sha256'])
if __name__=='__main__':main()
