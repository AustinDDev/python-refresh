import importlib.util
import os
import sys
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('week02_day03', p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
read_assets = m.read_assets
def test_example():
    assert read_assets('id,hostname\nA1,pc1\n') == [{'id':'A1','hostname':'pc1'}]
def test_boundary():
    assert read_assets('id,hostname\n') == []
