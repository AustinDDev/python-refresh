import importlib.util
import os
from pathlib import Path
from unittest.mock import Mock
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week03_day02',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
load_config=m.load_config
def test_example():
    assert load_config('{}',{})['timeout'] == 10
def test_boundary():
    assert load_config('{"timeout":20}',{'timeout':5})['timeout'] == 5
