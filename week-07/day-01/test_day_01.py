import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week07_day01',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
is_valid_port=m.is_valid_port
def test_example():
    assert is_valid_port(65535) is True
def test_boundary():
    assert is_valid_port(True) is False
