import importlib.util
import os
import sys
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('week02_day04', p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
save_inventory = m.save_inventory
def test_roundtrip(tmp_path):
    p = tmp_path / 'assets.json'
    assert save_inventory(p, [{'id':'A1'}]) is None
    assert p.read_text(encoding='utf-8').find('A1') >= 0
