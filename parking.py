
import sqlite3
import math
import re
from datetime import datetime

from database import connect_database, get_occupied_spaces

TOTAL_SPACES = 50
FIRST_HOUR_FEE = 2.00
EXTRA_HOUR_FEE = 1.50
MAXIMUM_DAILY_FEE = 15.00


def validate_registration(registration):
    registration = registration.strip().upper()
    registration = registration.replace(" ", "")

    if not re.fullmatch(r"[A-Z0-9]{2,8}", registration):
        return None

    return registration


def get_available_spaces():
    return TOTAL_SPACES - get_occupied_spaces()


def register_vehicle(registration):
    registration = validate_registration(registration)

    if registration is None:
        return False, "Invalid registration. Use 2–8 letters or numbers."

    if get_available_spaces() <= 0:
        return False, "The car park is full."

    with connect_database() as connection:
        existing = connection.execute("""
            SELECT record_id
            FROM parking_records
            WHERE registration = ?
            AND status = 'Parked'
        """, (registration,)).fetchone()

        if existing:
            return False, "This vehicle is already parked."

        entry_time = datetime.now().isoformat(timespec="seconds")

        connection.execute("""
            INSERT INTO parking_records
            (registration, entry_time, status)
            VALUES (?, ?, 'Parked')
        """, (registration, entry_time))

    return True, f"Vehicle {registration} registered successfully."


def calculate_fee(entry_time, exit_time):
    entry = datetime.fromisoformat(entry_time)
    exit = datetime.fromisoformat(exit_time)

    duration = (exit - entry).total_seconds() / 3600

    hours = max(1, math.ceil(duration))

    if hours == 1:
        fee = FIRST_HOUR_FEE
    else:
        fee = FIRST_HOUR_FEE + (
            (hours - 1) * EXTRA_HOUR_FEE
        )

    return min(fee, MAXIMUM_DAILY_FEE)


def exit_vehicle(registration):
    registration = validate_registration(registration)

    if registration is None:
        return False, "Invalid registration."

    with connect_database() as connection:
        record = connection.execute("""
            SELECT record_id, entry_time
            FROM parking_records
            WHERE registration = ?
            AND status = 'Parked'
        """, (registration,)).fetchone()

        if record is None:
            return False, "Vehicle is not currently parked."

        record_id, entry_time = record
        exit_time = datetime.now().isoformat(timespec="seconds")

        fee = calculate_fee(entry_time, exit_time)

        connection.execute("""
            UPDATE parking_records
            SET exit_time = ?,
                parking_fee = ?,
                status = 'Exited'
            WHERE record_id = ?
        """, (exit_time, fee, record_id))

    return True, f"Vehicle exited. Parking fee: £{fee:.2f}"

