import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week07_day03',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
parse_timeout=m.parse_timeout
def test_example():
    assert parse_timeout('10') == 10
def test_boundary():
    assert parse_timeout(1) == 1
