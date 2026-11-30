import importlib.util
import os
import sys
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week06_day05',p)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
parse_asset=m.parse_asset
def test_example():
    assert parse_asset({'id':'A1','hostname':'pc1'}).id == 'A1'
def test_boundary():
    assert parse_asset({'id':'A2','hostname':'pc2'}).hostname == 'pc2'
