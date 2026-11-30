import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week08_day04',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
publish_report=m.publish_report
def test_example():
    assert publish_report({},lambda r:None) is True
def test_boundary():
    assert publish_report({},lambda r: (_ for _ in ()).throw(AssertionError('unexpected write')),True) is False
