import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week05_day03',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
format_asset=m.format_asset
def test_example():
    assert format_asset('A1','pc1') == 'A1: pc1'
def test_boundary():
    assert format_asset('A2','server') == 'A2: server'
