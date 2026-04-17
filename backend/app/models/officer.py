from pydantic import BaseModel


class OfficerModel(BaseModel):
    name: str
    department: str
    zone: str | None = None
    workload: int = 0
    active: bool = True
    phone: str | None = None
