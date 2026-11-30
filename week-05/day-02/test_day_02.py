import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week05_day02',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
public_names=m.public_names
def test_example():
    assert public_names(['parse','_helper','format']) == ['format','parse']
def test_boundary():
    assert public_names(['_private']) == []
