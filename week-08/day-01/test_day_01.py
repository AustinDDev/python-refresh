import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week08_day01',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
validate_asset=m.validate_asset
def test_example():
    assert validate_asset({'id':'A1','hostname':' PC1 '})['hostname'] == 'pc1'
def test_boundary():
    assert validate_asset({'id':'A2','hostname':'pc2'})['id'] == 'A2'
