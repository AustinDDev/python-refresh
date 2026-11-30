import importlib.util
import os
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('exercise', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
hosts = m.hosts
def test_case_1():
    assert hosts([' PC1 ','pc1','']) == ['pc1']
def test_case_2():
    assert hosts([]) == []
