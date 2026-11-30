import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week05_day01',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
normalize_hostname=m.normalize_hostname
def test_example():
    assert normalize_hostname(' PC-01 ') == 'pc-01'
def test_boundary():
    assert normalize_hostname('SERVER') == 'server'
