import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week05_day05',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
health_summary=m.health_summary
def test_example():
    assert health_summary([10,30]) == {'count':2,'average':20}
def test_boundary():
    assert health_summary([]) == {'count':0,'average':None}
