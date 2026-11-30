import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week08_day03',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
sla_summary=m.sla_summary
def test_example():
    assert sla_summary([10,30,31],30) == {'total':3,'within':2}
def test_boundary():
    assert sla_summary([],30) == {'total':0,'within':0}
