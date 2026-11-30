import json
from pathlib import Path
def save_inventory(path, rows):
    Path(path).write_text(json.dumps(rows, indent=2), encoding='utf-8')
