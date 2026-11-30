import importlib.util
import os
import sys
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week06_day03',p)
m=importlib.util.module_from_spec(spec)
sys.modules[spec.name]=m
spec.loader.exec_module(m)
collect_pages=m.collect_pages
def test_example():
    assert collect_pages(lambda c: {'items':[1],'next':None}) == [1]
def test_boundary():
    assert collect_pages(lambda c: {'items':[1],'next':'b'} if c is None else {'items':[2],'next':None}) == [1,2]
