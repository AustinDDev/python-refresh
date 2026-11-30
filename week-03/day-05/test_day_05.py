import importlib.util
import os
from pathlib import Path
from unittest.mock import Mock
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week03_day05',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
summarize=m.summarize
def test_example():
    assert summarize([{'status':'ok'},{'status':'failed'},{'status':'ok'}]) == {'failed':1,'ok':2}
def test_boundary():
    assert summarize([]) == {}
