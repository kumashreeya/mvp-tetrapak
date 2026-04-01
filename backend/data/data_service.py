from abc import ABC, abstractmethod
from datetime import datetime
from typing import Optional

from .models import Machine, DowntimeLog, ProductionLog
from .mock_data import MACHINES, DOWNTIME_LOGS, PRODUCTION_LOGS


class DataService(ABC):
    """Abstract base class for data access.

    Implement this interface to swap mock data for a real database,
    Factory OS API, or any other data source.
    """

    @abstractmethod
    def get_machines(self, status: Optional[str] = None) -> list[Machine]:
        ...

    @abstractmethod
    def get_machine_by_id(self, machine_id: str) -> Optional[Machine]:
        ...

    @abstractmethod
    def get_downtime_logs(
        self,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[DowntimeLog]:
        ...

    @abstractmethod
    def get_production_logs(
        self,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[ProductionLog]:
        ...


class MockDataService(DataService):
    """In-memory mock implementation using hardcoded data."""

    def __init__(self) -> None:
        self._machines = list(MACHINES)
        self._downtime_logs = list(DOWNTIME_LOGS)
        self._production_logs = list(PRODUCTION_LOGS)

    def get_machines(self, status: Optional[str] = None) -> list[Machine]:
        machines = self._machines
        if status:
            machines = [m for m in machines if m.status == status]
        return machines

    def get_machine_by_id(self, machine_id: str) -> Optional[Machine]:
        for m in self._machines:
            if m.id == machine_id:
                return m
        return None

    def get_downtime_logs(
        self,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[DowntimeLog]:
        logs = self._downtime_logs
        if machine_id:
            logs = [l for l in logs if l.machine_id == machine_id]
        if start_date:
            start_dt = datetime.fromisoformat(start_date)
            logs = [l for l in logs if datetime.fromisoformat(l.start_time) >= start_dt]
        if end_date:
            end_dt = datetime.fromisoformat(end_date)
            logs = [l for l in logs if datetime.fromisoformat(l.start_time) <= end_dt]
        return logs

    def get_production_logs(
        self,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[ProductionLog]:
        logs = self._production_logs
        if machine_id:
            logs = [l for l in logs if l.machine_id == machine_id]
        if start_date:
            logs = [l for l in logs if l.date >= start_date]
        if end_date:
            logs = [l for l in logs if l.date <= end_date]
        return logs
