import importlib.util
import os
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week04_day05',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
plot_categories=m.plot_categories
def test_example():
    assert plot_categories(pd.DataFrame({'category':['network','network','hardware']})).get_ylabel() == 'Ticket count'
def test_boundary():
    assert len(plot_categories(pd.DataFrame({'category':['network','hardware']})).patches) == 2
