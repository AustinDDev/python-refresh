import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week07_day02',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
check_service=m.check_service
def test_example():
    assert check_service(lambda h:h=='pc1','pc1') is True
def test_boundary():
    assert check_service(lambda h:False,'pc2') is False
