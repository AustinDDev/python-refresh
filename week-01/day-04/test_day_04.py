import importlib.util
import os
from pathlib import Path
p = Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec = importlib.util.spec_from_file_location('exercise', p)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
disk_percent = m.disk_percent
def test_case_1():
    assert disk_percent(25,100) == 25
def test_case_2():
    assert disk_percent(0,1) == 0
