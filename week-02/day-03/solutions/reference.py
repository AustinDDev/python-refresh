import csv
from io import StringIO
def read_assets(text: str):
    reader = csv.DictReader(StringIO(text))
    if not {'id','hostname'}.issubset(reader.fieldnames or []):
        raise ValueError('missing columns')
    return list(reader)
