import importlib.util
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week04_day01',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
ticket_count=m.ticket_count
def test_example():
    assert ticket_count([{'id':1},{'id':2}]) == 2
def test_boundary():
    assert ticket_count([]) == 0
