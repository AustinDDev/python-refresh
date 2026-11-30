import importlib.util
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week04_day02',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
load_tickets=m.load_tickets
def test_example():
    assert load_tickets('id,category,minutes\n001,network,20\n').iloc[0]['id'] == '001'
def test_boundary():
    assert load_tickets('id,category,minutes\n').empty
