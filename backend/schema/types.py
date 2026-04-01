import strawberry
from typing import Optional


@strawberry.type
class MachineType:
    id: str
    name: str
    type: str
    location: str
    status: str
    installed_date: str


@strawberry.type
class DowntimeLogType:
    id: str
    machine_id: str
    start_time: str
    end_time: Optional[str]
    duration_minutes: int
    reason: str
    severity: str
    notes: str


@strawberry.type
class ProductionLogType:
    id: str
    machine_id: str
    date: str
    shift: str
    units_produced: int
    units_defective: int
    efficiency_percent: float
    product_type: str
