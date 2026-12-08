import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from database.db_manager import DatabaseManager
from database.seed_loader import seed_scene_links, seed_scenes, seed_words_and_phrases
from life_engine.scene_manager import list_scenes
from progress_engine.progress_manager import get_scene_progress
from scheduler_engine.spaced_repetition import get_due_reviews
from ui.home_screen import SectionButton, build_kivy_app, get_home_sections


@dataclass(frozen=True)
class HomeDashboard:
    schema_version: int
    scenes_count: int
    words_count: int
    phrases_count: int
    due_reviews_count: int
    completed_scenes_count: int
    sections: List[SectionButton]


def build_home_dashboard(db_path: str | Path | None = None) -> HomeDashboard:
    resolved_path = Path(db_path) if db_path is not None else (ROOT_DIR / "genesis.db")
    db = DatabaseManager(resolved_path)
    schema_version = db.initialize()

    conn = db.connect()
    try:
        words_cnt, phrases_cnt = seed_words_and_phrases(conn)
        scenes_cnt = seed_scenes(conn)
        seed_scene_links(conn)

        scenes = list_scenes(conn)
        completed_cnt = 0
        for sc in scenes:
            prog = get_scene_progress(conn, sc["id"])
            if prog and prog.get("completed"):
                completed_cnt += 1

        due_reviews = get_due_reviews(conn)
    finally:
        conn.close()

    return HomeDashboard(
        schema_version=schema_version,
        scenes_count=scenes_cnt,
        words_count=words_cnt,
        phrases_count=phrases_cnt,
        due_reviews_count=len(due_reviews),
        completed_scenes_count=completed_cnt,
        sections=get_home_sections(),
    )


def format_dashboard_summary(dashboard: HomeDashboard) -> str:
    return (
        f"GENESIS v{dashboard.schema_version} | "
        f"scenes={dashboard.scenes_count} (done={dashboard.completed_scenes_count}) | "
        f"words={dashboard.words_count} | phrases={dashboard.phrases_count} | "
        f"due_reviews={dashboard.due_reviews_count} | "
        f"sections={len(dashboard.sections)}"
    )


def main() -> None:
    dashboard = build_home_dashboard()
    print(format_dashboard_summary(dashboard))
    try:
        app = build_kivy_app()
        app.run()
    except ImportError:
        print("Kivy is not installed in Termux yet; CLI summary mode completed cleanly.")


if __name__ == "__main__":
    main()
