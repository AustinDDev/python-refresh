import importlib.util
import os
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('exercise', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
classify = m.classify
def test_case_1():
    assert classify([74,75,90]) == ['healthy','warning','critical']
def test_case_2():
    assert classify([]) == []
