#!/usr/bin/env python3
"""Sync an AppStore mirror, preserving havanlong.cv's independent landing page."""
import argparse
import shutil
import subprocess
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('checkout',type=Path,help='Existing leeorichi/appstore-domain-alias Git checkout')
args=parser.parse_args()
source=Path(__file__).resolve().parents[1]
assert (source/'site/index.html').is_file(), 'Run build_site.py first'
assert (args.checkout/'.git').exists(), 'Use a dedicated mirror checkout'
target=args.checkout/'site'
remote=subprocess.run(['git','-C',str(args.checkout),'config','--get','remote.origin.url'],capture_output=True,text=True,check=False).stdout.strip()
cname=(target/'CNAME').read_text().strip() if (target/'CNAME').is_file() else ''
if 'appstore-domain-alias' in remote or cname=='havanlong.cv' or (target/'site-role.json').is_file():
    print('Skipped: havanlong.cv is an independent landing/game site. Publish AppStore changes only to leeorichi.cv.')
    raise SystemExit(0)
if target.exists():shutil.rmtree(target)
shutil.copytree(source/'site',target)
if cname:(target/'CNAME').write_text(cname+'\n')
workflow=args.checkout/'.github/workflows';workflow.mkdir(parents=True,exist_ok=True)
shutil.copy2(source/'.github/workflows/deploy-site.yml',workflow/'deploy-site.yml')
print('Mirror site prepared; review, commit and push this checkout.')
