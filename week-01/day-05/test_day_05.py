import importlib.util
import os
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('exercise', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
parse_readings = m.parse_readings
def test_case_1():
    assert parse_readings(['10','bad',101]) == ([10.0],2)
def test_case_2():
    assert parse_readings([]) == ([],0)
