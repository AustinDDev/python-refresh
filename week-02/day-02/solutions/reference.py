import json
def load_assets(text: str):
    rows = json.loads(text)
    if not isinstance(rows,list) or any(not isinstance(r,dict) for r in rows):
        raise ValueError('expected array of objects')
    return rows
