import importlib.util
import os
import sys
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('week02_day05', p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
fetch_assets = m.fetch_assets
def test_example():
    assert fetch_assets(lambda path: (200,[{'id':'A1'}])) == [{'id':'A1'}]
def test_boundary():
    assert fetch_assets(lambda path: (200,[])) == []
