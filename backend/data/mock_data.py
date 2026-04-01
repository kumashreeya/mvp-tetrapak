from .models import Machine, DowntimeLog, ProductionLog


MACHINES: list[Machine] = [
    Machine(id="MCH-001", name="Filler A1", type="filler", location="Line 1", status="running", installed_date="2020-06-15"),
    Machine(id="MCH-002", name="Filler A2", type="filler", location="Line 1", status="running", installed_date="2021-01-10"),
    Machine(id="MCH-003", name="Filler A3", type="filler", location="Line 2", status="maintenance", installed_date="2018-03-22"),
    Machine(id="MCH-004", name="Capper B1", type="capper", location="Line 1", status="running", installed_date="2020-06-15"),
    Machine(id="MCH-005", name="Capper B2", type="capper", location="Line 2", status="idle", installed_date="2019-11-08"),
    Machine(id="MCH-006", name="Labeler C1", type="labeler", location="Line 1", status="running", installed_date="2022-02-14"),
    Machine(id="MCH-007", name="Labeler C2", type="labeler", location="Line 2", status="error", installed_date="2017-09-30"),
    Machine(id="MCH-008", name="Palletizer D1", type="palletizer", location="Line 1", status="running", installed_date="2021-07-20"),
    Machine(id="MCH-009", name="Sterilizer E1", type="sterilizer", location="Line 3", status="running", installed_date="2023-01-05"),
    Machine(id="MCH-010", name="Sterilizer E2", type="sterilizer", location="Line 3", status="idle", installed_date="2019-04-18"),
]

DOWNTIME_LOGS: list[DowntimeLog] = [
    # Machine A1 - Filler
    DowntimeLog(id="DT-001", machine_id="MCH-001", start_time="2026-03-01T06:00:00", end_time="2026-03-01T06:45:00", duration_minutes=45, reason="cleaning", severity="low", notes="Scheduled CIP cleaning cycle"),
    DowntimeLog(id="DT-002", machine_id="MCH-001", start_time="2026-03-05T14:30:00", end_time="2026-03-05T15:10:00", duration_minutes=40, reason="changeover", severity="low", notes="Product changeover from milk to juice"),
    DowntimeLog(id="DT-003", machine_id="MCH-001", start_time="2026-03-12T09:15:00", end_time="2026-03-12T09:45:00", duration_minutes=30, reason="cleaning", severity="low", notes="Mid-shift rinse"),
    DowntimeLog(id="DT-004", machine_id="MCH-001", start_time="2026-03-20T11:00:00", end_time="2026-03-20T11:20:00", duration_minutes=20, reason="changeover", severity="low", notes="Switch to cream line"),
    # Machine A3 - Filler (older, more issues)
    DowntimeLog(id="DT-005", machine_id="MCH-003", start_time="2026-03-02T08:00:00", end_time="2026-03-02T11:30:00", duration_minutes=210, reason="mechanical_failure", severity="critical", notes="Main pump bearing failure, emergency repair"),
    DowntimeLog(id="DT-006", machine_id="MCH-003", start_time="2026-03-08T10:00:00", end_time="2026-03-08T11:15:00", duration_minutes=75, reason="electrical", severity="high", notes="PLC communication fault with HMI"),
    DowntimeLog(id="DT-007", machine_id="MCH-003", start_time="2026-03-15T07:30:00", end_time="2026-03-15T08:45:00", duration_minutes=75, reason="mechanical_failure", severity="high", notes="Fill valve stuck, manual override required"),
    DowntimeLog(id="DT-008", machine_id="MCH-003", start_time="2026-03-22T13:00:00", end_time="2026-03-22T15:00:00", duration_minutes=120, reason="mechanical_failure", severity="critical", notes="Conveyor belt misalignment causing jams"),
    DowntimeLog(id="DT-009", machine_id="MCH-003", start_time="2026-03-28T06:00:00", end_time=None, duration_minutes=480, reason="mechanical_failure", severity="critical", notes="Scheduled major overhaul - still in progress"),
    # Machine B1 - Capper
    DowntimeLog(id="DT-010", machine_id="MCH-004", start_time="2026-03-03T15:00:00", end_time="2026-03-03T15:30:00", duration_minutes=30, reason="changeover", severity="low", notes="Cap size changeover"),
    DowntimeLog(id="DT-011", machine_id="MCH-004", start_time="2026-03-10T09:00:00", end_time="2026-03-10T09:25:00", duration_minutes=25, reason="operator_error", severity="medium", notes="Wrong cap type loaded, line cleared"),
    DowntimeLog(id="DT-012", machine_id="MCH-004", start_time="2026-03-18T14:00:00", end_time="2026-03-18T14:15:00", duration_minutes=15, reason="cleaning", severity="low", notes="Quick sanitize"),
    # Machine B2 - Capper
    DowntimeLog(id="DT-013", machine_id="MCH-005", start_time="2026-03-04T10:00:00", end_time="2026-03-04T12:30:00", duration_minutes=150, reason="electrical", severity="high", notes="Motor drive fault, replaced VFD"),
    DowntimeLog(id="DT-014", machine_id="MCH-005", start_time="2026-03-14T08:00:00", end_time="2026-03-14T08:45:00", duration_minutes=45, reason="mechanical_failure", severity="medium", notes="Torque head calibration drift"),
    DowntimeLog(id="DT-015", machine_id="MCH-005", start_time="2026-03-25T11:00:00", end_time="2026-03-25T11:30:00", duration_minutes=30, reason="cleaning", severity="low", notes="Scheduled cleaning"),
    # Machine C1 - Labeler
    DowntimeLog(id="DT-016", machine_id="MCH-006", start_time="2026-03-06T13:00:00", end_time="2026-03-06T13:20:00", duration_minutes=20, reason="changeover", severity="low", notes="Label roll change"),
    DowntimeLog(id="DT-017", machine_id="MCH-006", start_time="2026-03-19T10:30:00", end_time="2026-03-19T10:50:00", duration_minutes=20, reason="operator_error", severity="medium", notes="Labels applied off-center, readjusted"),
    # Machine C2 - Labeler (old, error-prone)
    DowntimeLog(id="DT-018", machine_id="MCH-007", start_time="2026-03-01T09:00:00", end_time="2026-03-01T12:00:00", duration_minutes=180, reason="mechanical_failure", severity="critical", notes="Label applicator arm jammed"),
    DowntimeLog(id="DT-019", machine_id="MCH-007", start_time="2026-03-07T14:00:00", end_time="2026-03-07T15:30:00", duration_minutes=90, reason="electrical", severity="high", notes="Sensor array failure on detection unit"),
    DowntimeLog(id="DT-020", machine_id="MCH-007", start_time="2026-03-13T08:00:00", end_time="2026-03-13T09:00:00", duration_minutes=60, reason="mechanical_failure", severity="high", notes="Glue system clogged"),
    DowntimeLog(id="DT-021", machine_id="MCH-007", start_time="2026-03-21T11:00:00", end_time="2026-03-21T14:00:00", duration_minutes=180, reason="mechanical_failure", severity="critical", notes="Complete label head replacement"),
    DowntimeLog(id="DT-022", machine_id="MCH-007", start_time="2026-03-27T07:00:00", end_time="2026-03-27T08:00:00", duration_minutes=60, reason="electrical", severity="medium", notes="Intermittent power supply issue"),
    # Machine D1 - Palletizer
    DowntimeLog(id="DT-023", machine_id="MCH-008", start_time="2026-03-09T16:00:00", end_time="2026-03-09T16:30:00", duration_minutes=30, reason="changeover", severity="low", notes="Pallet pattern change for new SKU"),
    DowntimeLog(id="DT-024", machine_id="MCH-008", start_time="2026-03-17T10:00:00", end_time="2026-03-17T10:45:00", duration_minutes=45, reason="mechanical_failure", severity="medium", notes="Gripper alignment off, recalibrated"),
    # Machine E1 - Sterilizer
    DowntimeLog(id="DT-025", machine_id="MCH-009", start_time="2026-03-11T06:00:00", end_time="2026-03-11T06:30:00", duration_minutes=30, reason="cleaning", severity="low", notes="Scheduled sterilization cycle verification"),
    DowntimeLog(id="DT-026", machine_id="MCH-009", start_time="2026-03-23T08:00:00", end_time="2026-03-23T08:20:00", duration_minutes=20, reason="operator_error", severity="medium", notes="Temperature setpoint entered incorrectly"),
    # Machine E2 - Sterilizer
    DowntimeLog(id="DT-027", machine_id="MCH-010", start_time="2026-03-05T12:00:00", end_time="2026-03-05T13:30:00", duration_minutes=90, reason="electrical", severity="high", notes="Heating element control board failure"),
    DowntimeLog(id="DT-028", machine_id="MCH-010", start_time="2026-03-16T09:00:00", end_time="2026-03-16T09:45:00", duration_minutes=45, reason="cleaning", severity="low", notes="Deep clean of sterilization chamber"),
    DowntimeLog(id="DT-029", machine_id="MCH-010", start_time="2026-03-26T14:00:00", end_time="2026-03-26T15:00:00", duration_minutes=60, reason="mechanical_failure", severity="medium", notes="Steam valve leak detected and repaired"),
    # Machine A2 - Filler
    DowntimeLog(id="DT-030", machine_id="MCH-002", start_time="2026-03-10T07:00:00", end_time="2026-03-10T07:30:00", duration_minutes=30, reason="cleaning", severity="low", notes="Routine CIP"),
    DowntimeLog(id="DT-031", machine_id="MCH-002", start_time="2026-03-24T15:00:00", end_time="2026-03-24T15:20:00", duration_minutes=20, reason="changeover", severity="low", notes="Nozzle swap for yogurt line"),
]

PRODUCTION_LOGS: list[ProductionLog] = [
    # Machine A1 - Filler (high performer)
    ProductionLog(id="PL-001", machine_id="MCH-001", date="2026-03-01", shift="morning", units_produced=4800, units_defective=12, efficiency_percent=96.0, product_type="milk_1L"),
    ProductionLog(id="PL-002", machine_id="MCH-001", date="2026-03-01", shift="afternoon", units_produced=4650, units_defective=18, efficiency_percent=93.0, product_type="milk_1L"),
    ProductionLog(id="PL-003", machine_id="MCH-001", date="2026-03-01", shift="night", units_produced=4200, units_defective=25, efficiency_percent=84.0, product_type="milk_1L"),
    ProductionLog(id="PL-004", machine_id="MCH-001", date="2026-03-02", shift="morning", units_produced=4900, units_defective=10, efficiency_percent=98.0, product_type="juice_500ml"),
    ProductionLog(id="PL-005", machine_id="MCH-001", date="2026-03-02", shift="afternoon", units_produced=4700, units_defective=15, efficiency_percent=94.0, product_type="juice_500ml"),
    ProductionLog(id="PL-006", machine_id="MCH-001", date="2026-03-03", shift="morning", units_produced=4850, units_defective=8, efficiency_percent=97.0, product_type="milk_1L"),
    ProductionLog(id="PL-007", machine_id="MCH-001", date="2026-03-05", shift="morning", units_produced=4600, units_defective=20, efficiency_percent=92.0, product_type="cream_250ml"),
    ProductionLog(id="PL-008", machine_id="MCH-001", date="2026-03-05", shift="afternoon", units_produced=4100, units_defective=30, efficiency_percent=82.0, product_type="cream_250ml"),
    # Machine A2 - Filler
    ProductionLog(id="PL-009", machine_id="MCH-002", date="2026-03-01", shift="morning", units_produced=4750, units_defective=14, efficiency_percent=95.0, product_type="milk_1L"),
    ProductionLog(id="PL-010", machine_id="MCH-002", date="2026-03-01", shift="afternoon", units_produced=4600, units_defective=22, efficiency_percent=92.0, product_type="milk_1L"),
    ProductionLog(id="PL-011", machine_id="MCH-002", date="2026-03-02", shift="morning", units_produced=4800, units_defective=11, efficiency_percent=96.0, product_type="juice_500ml"),
    ProductionLog(id="PL-012", machine_id="MCH-002", date="2026-03-03", shift="morning", units_produced=4700, units_defective=16, efficiency_percent=94.0, product_type="yogurt_200ml"),
    ProductionLog(id="PL-013", machine_id="MCH-002", date="2026-03-10", shift="morning", units_produced=3800, units_defective=35, efficiency_percent=76.0, product_type="milk_1L"),
    ProductionLog(id="PL-014", machine_id="MCH-002", date="2026-03-10", shift="afternoon", units_produced=4500, units_defective=19, efficiency_percent=90.0, product_type="milk_1L"),
    # Machine A3 - Filler (problematic, lower output)
    ProductionLog(id="PL-015", machine_id="MCH-003", date="2026-03-01", shift="morning", units_produced=3200, units_defective=48, efficiency_percent=64.0, product_type="milk_1L"),
    ProductionLog(id="PL-016", machine_id="MCH-003", date="2026-03-03", shift="morning", units_produced=3800, units_defective=40, efficiency_percent=76.0, product_type="juice_500ml"),
    ProductionLog(id="PL-017", machine_id="MCH-003", date="2026-03-08", shift="morning", units_produced=2900, units_defective=55, efficiency_percent=58.0, product_type="milk_1L"),
    ProductionLog(id="PL-018", machine_id="MCH-003", date="2026-03-15", shift="afternoon", units_produced=3100, units_defective=42, efficiency_percent=62.0, product_type="milk_1L"),
    # Machine B1 - Capper
    ProductionLog(id="PL-019", machine_id="MCH-004", date="2026-03-01", shift="morning", units_produced=4900, units_defective=5, efficiency_percent=98.0, product_type="milk_1L"),
    ProductionLog(id="PL-020", machine_id="MCH-004", date="2026-03-01", shift="afternoon", units_produced=4800, units_defective=8, efficiency_percent=96.0, product_type="milk_1L"),
    ProductionLog(id="PL-021", machine_id="MCH-004", date="2026-03-02", shift="morning", units_produced=4850, units_defective=6, efficiency_percent=97.0, product_type="juice_500ml"),
    ProductionLog(id="PL-022", machine_id="MCH-004", date="2026-03-03", shift="morning", units_produced=4750, units_defective=10, efficiency_percent=95.0, product_type="milk_1L"),
    ProductionLog(id="PL-023", machine_id="MCH-004", date="2026-03-10", shift="morning", units_produced=4600, units_defective=12, efficiency_percent=92.0, product_type="milk_1L"),
    # Machine B2 - Capper
    ProductionLog(id="PL-024", machine_id="MCH-005", date="2026-03-01", shift="morning", units_produced=4500, units_defective=20, efficiency_percent=90.0, product_type="milk_1L"),
    ProductionLog(id="PL-025", machine_id="MCH-005", date="2026-03-04", shift="morning", units_produced=2000, units_defective=45, efficiency_percent=40.0, product_type="juice_500ml"),
    ProductionLog(id="PL-026", machine_id="MCH-005", date="2026-03-14", shift="morning", units_produced=3900, units_defective=28, efficiency_percent=78.0, product_type="milk_1L"),
    # Machine C1 - Labeler
    ProductionLog(id="PL-027", machine_id="MCH-006", date="2026-03-01", shift="morning", units_produced=5000, units_defective=8, efficiency_percent=100.0, product_type="milk_1L"),
    ProductionLog(id="PL-028", machine_id="MCH-006", date="2026-03-02", shift="morning", units_produced=4950, units_defective=10, efficiency_percent=99.0, product_type="juice_500ml"),
    ProductionLog(id="PL-029", machine_id="MCH-006", date="2026-03-06", shift="morning", units_produced=4700, units_defective=15, efficiency_percent=94.0, product_type="milk_1L"),
    ProductionLog(id="PL-030", machine_id="MCH-006", date="2026-03-06", shift="afternoon", units_produced=4800, units_defective=12, efficiency_percent=96.0, product_type="milk_1L"),
    ProductionLog(id="PL-031", machine_id="MCH-006", date="2026-03-19", shift="morning", units_produced=4400, units_defective=22, efficiency_percent=88.0, product_type="yogurt_200ml"),
    # Machine C2 - Labeler (error-prone)
    ProductionLog(id="PL-032", machine_id="MCH-007", date="2026-03-01", shift="morning", units_produced=2500, units_defective=75, efficiency_percent=50.0, product_type="milk_1L"),
    ProductionLog(id="PL-033", machine_id="MCH-007", date="2026-03-07", shift="morning", units_produced=2800, units_defective=60, efficiency_percent=56.0, product_type="juice_500ml"),
    ProductionLog(id="PL-034", machine_id="MCH-007", date="2026-03-13", shift="morning", units_produced=3000, units_defective=50, efficiency_percent=60.0, product_type="milk_1L"),
    ProductionLog(id="PL-035", machine_id="MCH-007", date="2026-03-21", shift="afternoon", units_produced=2200, units_defective=80, efficiency_percent=44.0, product_type="cream_250ml"),
    # Machine D1 - Palletizer
    ProductionLog(id="PL-036", machine_id="MCH-008", date="2026-03-01", shift="morning", units_produced=4800, units_defective=4, efficiency_percent=96.0, product_type="milk_1L"),
    ProductionLog(id="PL-037", machine_id="MCH-008", date="2026-03-02", shift="morning", units_produced=4750, units_defective=6, efficiency_percent=95.0, product_type="juice_500ml"),
    ProductionLog(id="PL-038", machine_id="MCH-008", date="2026-03-09", shift="morning", units_produced=4600, units_defective=10, efficiency_percent=92.0, product_type="milk_1L"),
    ProductionLog(id="PL-039", machine_id="MCH-008", date="2026-03-09", shift="afternoon", units_produced=4400, units_defective=15, efficiency_percent=88.0, product_type="milk_1L"),
    ProductionLog(id="PL-040", machine_id="MCH-008", date="2026-03-17", shift="morning", units_produced=4300, units_defective=18, efficiency_percent=86.0, product_type="yogurt_200ml"),
    # Machine E1 - Sterilizer
    ProductionLog(id="PL-041", machine_id="MCH-009", date="2026-03-01", shift="morning", units_produced=4900, units_defective=3, efficiency_percent=98.0, product_type="milk_1L"),
    ProductionLog(id="PL-042", machine_id="MCH-009", date="2026-03-02", shift="morning", units_produced=4850, units_defective=5, efficiency_percent=97.0, product_type="juice_500ml"),
    ProductionLog(id="PL-043", machine_id="MCH-009", date="2026-03-11", shift="morning", units_produced=4700, units_defective=8, efficiency_percent=94.0, product_type="milk_1L"),
    ProductionLog(id="PL-044", machine_id="MCH-009", date="2026-03-23", shift="morning", units_produced=4500, units_defective=12, efficiency_percent=90.0, product_type="cream_250ml"),
    # Machine E2 - Sterilizer
    ProductionLog(id="PL-045", machine_id="MCH-010", date="2026-03-01", shift="morning", units_produced=4600, units_defective=15, efficiency_percent=92.0, product_type="milk_1L"),
    ProductionLog(id="PL-046", machine_id="MCH-010", date="2026-03-05", shift="morning", units_produced=3200, units_defective=40, efficiency_percent=64.0, product_type="juice_500ml"),
    ProductionLog(id="PL-047", machine_id="MCH-010", date="2026-03-16", shift="morning", units_produced=4400, units_defective=18, efficiency_percent=88.0, product_type="milk_1L"),
    ProductionLog(id="PL-048", machine_id="MCH-010", date="2026-03-26", shift="morning", units_produced=4300, units_defective=20, efficiency_percent=86.0, product_type="cream_250ml"),
    ProductionLog(id="PL-049", machine_id="MCH-010", date="2026-03-26", shift="afternoon", units_produced=4100, units_defective=25, efficiency_percent=82.0, product_type="cream_250ml"),
    ProductionLog(id="PL-050", machine_id="MCH-010", date="2026-03-28", shift="morning", units_produced=4500, units_defective=14, efficiency_percent=90.0, product_type="milk_1L"),
]
