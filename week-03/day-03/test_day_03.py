import importlib.util
import os
from pathlib import Path
from unittest.mock import Mock
p=Path(__file__).parent / ('starter.py' if os.getenv('ACADEMY_STUDENT') else 'solutions/reference.py')
spec=importlib.util.spec_from_file_location('week03_day03',p)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
record_result=m.record_result
def test_logging():
    logger=Mock()
    assert record_result(logger,'A1',True) is None
    assert logger.info.call_args.args == ('asset %s succeeded','A1')
    record_result(logger,'A2',False)
    logger.warning.assert_called_once_with('asset %s failed','A2')
