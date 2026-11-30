from dataclasses import dataclass
@dataclass(frozen=True)
class Asset:
    id: str
    hostname: str
def parse_asset(payload):
    if not isinstance(payload,dict) or any(not isinstance(payload.get(k),str) or not payload[k].strip() for k in ('id','hostname')):
        raise ValueError('invalid asset response')
    return Asset(payload['id'],payload['hostname'])
