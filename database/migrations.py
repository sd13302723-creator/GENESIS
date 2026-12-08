import sqlite3
from typing import Callable, Dict

from database.schema import CREATE_TABLES_SQL, SCHEMA_VERSION


def _migrate_to_v1(conn: sqlite3.Connection) -> None:
    conn.executescript(CREATE_TABLES_SQL)
    conn.execute(
        """
        INSERT OR IGNORE INTO users (id, display_name)
        VALUES (1, 'Local User');
        """
    )


MIGRATIONS: Dict[int, Callable[[sqlite3.Connection], None]] = {
    1: _migrate_to_v1,
}


def apply_migrations(conn: sqlite3.Connection, target_version: int = SCHEMA_VERSION) -> int:
    conn.execute("PRAGMA foreign_keys = ON;")
    current_version = conn.execute("PRAGMA user_version;").fetchone()[0]

    if current_version > target_version:
        raise RuntimeError(
            f"Database user_version ({current_version}) is newer than supported schema ({target_version})."
        )

    for next_ver in range(current_version + 1, target_version + 1):
        step = MIGRATIONS.get(next_ver)
        if step is None:
            raise RuntimeError(f"Missing migration step for version {next_ver}.")
        step(conn)
        conn.execute(f"PRAGMA user_version = {next_ver};")

    conn.commit()
    return conn.execute("PRAGMA user_version;").fetchone()[0]
