import importlib.util
import os
import sys
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week06_day04',p)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
request_with_retry=m.request_with_retry
def test_example():
    assert request_with_retry(lambda:(200,{}),lambda s:None) == (200,{})
def test_boundary():
    assert request_with_retry(lambda:(503,{}),lambda s:None,2) == (503,{})
