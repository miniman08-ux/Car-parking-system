
import sqlite3
from pathlib import Path

DATABASE = Path(__file__).parent / "parking.db"


def connect_database():
    return sqlite3.connect(DATABASE)


def create_database():
    with connect_database() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS parking_records (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                registration TEXT NOT NULL,
                entry_time TEXT NOT NULL,
                exit_time TEXT,
                parking_fee REAL DEFAULT 0,
                status TEXT NOT NULL
            )
        """)


def get_occupied_spaces():
    with connect_database() as connection:
        result = connection.execute("""
            SELECT COUNT(*)
            FROM parking_records
            WHERE status = 'Parked'
        """).fetchone()

    return result[0]


def get_parking_history():
    with connect_database() as connection:
        records = connection.execute("""
            SELECT record_id, registration, entry_time,
                   exit_time, parking_fee, status
            FROM parking_records
            ORDER BY record_id DESC
        """).fetchall()

    return records
