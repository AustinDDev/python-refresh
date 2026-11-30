import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week08_day05',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
release_ready=m.release_ready
def test_example():
    assert release_ready({'tests':True,'docs':True,'security':True,'build':True}) is True
def test_boundary():
    assert release_ready({'tests':True}) is False
