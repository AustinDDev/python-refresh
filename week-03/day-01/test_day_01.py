import importlib.util
import os
from pathlib import Path
from unittest.mock import Mock
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week03_day01',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
parse_args=m.parse_args
def test_example():
    assert parse_args(['--input','a','--output','b']).output == 'b'
def test_boundary():
    assert parse_args(['--input','a','--output','b','--dry-run']).dry_run is True
