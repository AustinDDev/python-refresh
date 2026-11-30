import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week07_day05',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
release_tag=m.release_tag
def test_example():
    assert release_tag('1.2.3') == 'v1.2.3'
def test_boundary():
    assert release_tag('0.1.0') == 'v0.1.0'
