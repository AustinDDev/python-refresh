import importlib.util
import os
from pathlib import Path
from unittest.mock import Mock
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week03_day04',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
run_batch=m.run_batch
def test_example():
    assert run_batch(['1','bad','2'],int) == ([1,2],['bad'])
def test_boundary():
    assert run_batch([],int) == ([],[])
