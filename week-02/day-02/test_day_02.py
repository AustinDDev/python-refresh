import importlib.util
import os
import sys
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('week02_day02', p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
load_assets = m.load_assets
def test_example():
    assert load_assets('[{"id":"A1"}]') == [{"id":"A1"}]
def test_boundary():
    assert load_assets('[]') == []
