import importlib.util
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week04_day04',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
clean_tickets=m.clean_tickets
def test_example():
    assert len(clean_tickets(pd.DataFrame({'category':[' Network ','other'],'minutes':['20','bad']}))) == 1
def test_boundary():
    assert clean_tickets(pd.DataFrame({'category':[' Network '],'minutes':[20]})).iloc[0]['category'] == 'network'
