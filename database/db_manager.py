import os
import sqlite3
from pathlib import Path
from typing import Union

from database.migrations import apply_migrations
from database.schema import SCHEMA_VERSION


def get_default_db_path() -> Path:
    base_dir = Path(os.environ.get("GENESIS_DATA_DIR") or Path(__file__).resolve().parent.parent / "data")
    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir / "genesis.db"


class DatabaseManager:
    def __init__(self, db_path: Union[str, os.PathLike, None] = None) -> None:
        self.db_path = Path(db_path) if db_path is not None else get_default_db_path()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    def initialize(self, target_version: int = SCHEMA_VERSION) -> int:
        conn = self.connect()
        try:
            return apply_migrations(conn, target_version=target_version)
        finally:
            conn.close()
