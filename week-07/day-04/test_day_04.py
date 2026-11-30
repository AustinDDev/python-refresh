import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week07_day04',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
active_hosts=m.active_hosts
def test_example():
    assert active_hosts([{'hostname':'b','active':True},{'hostname':'a','active':False}]) == ['b']
def test_boundary():
    assert active_hosts([]) == []
