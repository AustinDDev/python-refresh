import importlib.util
import os
import sys
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week06_day01',p)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
get_json=m.get_json
def test_example():
    assert get_json(lambda path,timeout:(200,{'id':1}),'/assets') == {'id':1}
def test_boundary():
    assert get_json(lambda path,timeout:(200,timeout),'/assets') == 5
