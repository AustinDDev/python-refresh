import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week08_day02',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
reconcile=m.reconcile
def test_example():
    assert reconcile(['A1'],['A2']) == {'added':['A2'],'removed':['A1'],'shared':[]}
def test_boundary():
    assert reconcile(['A1'],['A1'])['shared'] == ['A1']
