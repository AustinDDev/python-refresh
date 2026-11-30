import importlib.util
import os
import sys
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('week02_day01', p)
m = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = m
spec.loader.exec_module(m)
Asset = m.Asset
def test_example():
    assert Asset('A1',' PC1 ').hostname == 'pc1'
def test_boundary():
    assert Asset('A2','PC2').asset_id == 'A2'
