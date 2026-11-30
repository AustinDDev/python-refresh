import importlib.util
import os
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('exercise', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
cpu_percent = m.cpu_percent
def test_case_1():
    assert cpu_percent('42.5') == 42.5
def test_case_2():
    assert cpu_percent('nan') is None
def test_case_3():
    assert cpu_percent(101) is None
