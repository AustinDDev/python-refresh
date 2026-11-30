from dataclasses import dataclass
@dataclass(frozen=True)
class Asset:
    asset_id: str
    hostname: str
    def __post_init__(self):
        object.__setattr__(self, 'hostname', self.hostname.strip().lower())
