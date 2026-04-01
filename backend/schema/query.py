import strawberry
from typing import Optional

from .types import MachineType, DowntimeLogType, ProductionLogType


@strawberry.type
class Query:
    @strawberry.field
    def machines(
        self,
        info: strawberry.types.Info,
        status: Optional[str] = None,
    ) -> list[MachineType]:
        svc = info.context["data_service"]
        return [
            MachineType(
                id=m.id, name=m.name, type=m.type,
                location=m.location, status=m.status,
                installed_date=m.installed_date,
            )
            for m in svc.get_machines(status=status)
        ]

    @strawberry.field
    def machine(
        self,
        info: strawberry.types.Info,
        machine_id: str,
    ) -> Optional[MachineType]:
        svc = info.context["data_service"]
        m = svc.get_machine_by_id(machine_id)
        if m is None:
            return None
        return MachineType(
            id=m.id, name=m.name, type=m.type,
            location=m.location, status=m.status,
            installed_date=m.installed_date,
        )

    @strawberry.field
    def downtime_logs(
        self,
        info: strawberry.types.Info,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[DowntimeLogType]:
        svc = info.context["data_service"]
        return [
            DowntimeLogType(
                id=d.id, machine_id=d.machine_id,
                start_time=d.start_time, end_time=d.end_time,
                duration_minutes=d.duration_minutes, reason=d.reason,
                severity=d.severity, notes=d.notes,
            )
            for d in svc.get_downtime_logs(
                machine_id=machine_id,
                start_date=start_date,
                end_date=end_date,
            )
        ]

    @strawberry.field
    def production_logs(
        self,
        info: strawberry.types.Info,
        machine_id: Optional[str] = None,
        start_date: Optional[str] = None,
        end_date: Optional[str] = None,
    ) -> list[ProductionLogType]:
        svc = info.context["data_service"]
        return [
            ProductionLogType(
                id=p.id, machine_id=p.machine_id,
                date=p.date, shift=p.shift,
                units_produced=p.units_produced,
                units_defective=p.units_defective,
                efficiency_percent=p.efficiency_percent,
                product_type=p.product_type,
            )
            for p in svc.get_production_logs(
                machine_id=machine_id,
                start_date=start_date,
                end_date=end_date,
            )
        ]
