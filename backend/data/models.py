from dataclasses import dataclass
from typing import Optional


@dataclass
class Machine:
    id: str
    name: str
    type: str  # "filler", "capper", "labeler", "palletizer", "sterilizer"
    location: str  # "Line 1", "Line 2", "Line 3"
    status: str  # "running", "idle", "maintenance", "error"
    installed_date: str  # ISO date


@dataclass
class DowntimeLog:
    id: str
    machine_id: str
    start_time: str  # ISO datetime
    end_time: Optional[str]  # ISO datetime, None if ongoing
    duration_minutes: int
    reason: str  # "mechanical_failure", "cleaning", "changeover", "electrical", "operator_error"
    severity: str  # "low", "medium", "high", "critical"
    notes: str


@dataclass
class ProductionLog:
    id: str
    machine_id: str
    date: str  # ISO date
    shift: str  # "morning", "afternoon", "night"
    units_produced: int
    units_defective: int
    efficiency_percent: float
    product_type: str  # "milk_1L", "juice_500ml", "yogurt_200ml", "cream_250ml"
