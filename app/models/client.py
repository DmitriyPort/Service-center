from dataclasses import dataclass
@dataclass
class Client:
    id: int | None
    full_name: str
    phone: str
    email: str = ""
