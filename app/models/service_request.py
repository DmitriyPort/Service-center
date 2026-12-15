from dataclasses import dataclass
from datetime import datetime
@dataclass
class ServiceRequest:
    id: int | None
    client_id: int
    equipment: str
    problem: str
    status: str = "Новая"
    created_at: str = ""
    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat(timespec="seconds")
