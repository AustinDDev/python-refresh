import importlib.util
import os
from pathlib import Path
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week05_day04',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
read_dependencies=m.read_dependencies
def test_example():
    assert read_dependencies('[project]\ndependencies=["httpx>=0.27"]') == ['httpx>=0.27']
def test_boundary():
    assert read_dependencies('[project]\nname="demo"') == []
