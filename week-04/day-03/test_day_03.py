import importlib.util
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week04_day03',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
mean_minutes=m.mean_minutes
def test_example():
    assert mean_minutes([10,20,float('nan')]) == 15
def test_boundary():
    assert mean_minutes([]) is None
