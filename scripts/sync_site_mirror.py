#!/usr/bin/env python3
"""Copy the locally prepared site into an existing mirror checkout, ready to commit."""
import argparse
import shutil
from pathlib import Path
parser=argparse.ArgumentParser()
parser.add_argument('checkout',type=Path,help='Existing leeorichi/appstore-domain-alias Git checkout')
args=parser.parse_args()
source=Path(__file__).resolve().parents[1]
assert (source/'site/index.html').is_file(), 'Run build_site.py first'
assert (args.checkout/'.git').exists(), 'Use a dedicated mirror checkout'
target=args.checkout/'site'
if target.exists():shutil.rmtree(target)
shutil.copytree(source/'site',target)
(target/'CNAME').write_text('havanlong.cv\n')
workflow=args.checkout/'.github/workflows';workflow.mkdir(parents=True,exist_ok=True)
shutil.copy2(source/'.github/workflows/deploy-site.yml',workflow/'deploy-site.yml')
print('Mirror site prepared; review, commit and push this checkout.')
