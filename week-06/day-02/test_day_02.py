import importlib.util
import os
import sys
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week06_day02',p)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
auth_headers=m.auth_headers
def test_example():
    assert auth_headers('synthetic-token') == {'Authorization':'Bearer synthetic-token'}
def test_boundary():
    assert auth_headers('demo')['Authorization'] == 'Bearer demo'
