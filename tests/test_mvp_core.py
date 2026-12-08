import os
import sys
import tempfile
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from content_catalog.scene_loader import load_scene_bundle
from database.db_manager import DatabaseManager
from database.seed_loader import seed_scene_links, seed_scenes, seed_words_and_phrases
from grammar_engine.speech_map import get_speech_map_blocks
from grammar_engine.tense_analyzer import get_tense_breakdown
from practice_engine.mistake_detector import list_errors, record_mistake
from progress_engine.progress_manager import get_scene_progress, record_scene_progress
from scheduler_engine.spaced_repetition import compute_interval_days, get_due_reviews, schedule_review


def run_all_checks() -> None:
    tmp_dir = os.environ.get("TMPDIR") or tempfile.gettempdir()
    db_path = Path(tmp_dir) / "genesis_mvp_test.db"
    if db_path.exists():
        db_path.unlink()

    try:
        db = DatabaseManager(db_path)
        ver = db.initialize()
        assert ver == 1, f"Expected schema version 1, got {ver}"

        conn = db.connect()
        try:
            user_cnt = conn.execute("SELECT COUNT(*) FROM users WHERE id = 1;").fetchone()[0]
            assert user_cnt == 1, "Default local user id=1 missing"

            words_cnt, phrases_cnt = seed_words_and_phrases(conn)
            assert words_cnt >= 50, f"Expected at least 50 words, got {words_cnt}"
            assert phrases_cnt >= 20, f"Expected at least 20 phrases, got {phrases_cnt}"

            scenes_cnt = seed_scenes(conn)
            assert scenes_cnt == 5, f"Expected 5 scenes, got {scenes_cnt}"

            word_links, phrase_links = seed_scene_links(conn)
            assert word_links > 0 and phrase_links > 0, "Scene links were not created"

            bundle = load_scene_bundle(conn, "restaurant")
            assert bundle is not None, "Scene 'restaurant' should exist"
            assert len(bundle.words) > 0 and len(bundle.phrases) > 0

            blocks = get_speech_map_blocks()
            assert len(blocks) == 3, f"Expected 3 speech map blocks, got {len(blocks)}"
            for blk in blocks:
                assert blk.color_label_ru.strip() != "", "Color text label must not be empty"

            tense = get_tense_breakdown("going_to")
            assert "going to" in tense.sentence_en.lower()

            record_scene_progress(conn, bundle.id, score=88.0, completed=True)
            prog = get_scene_progress(conn, bundle.id)
            assert prog is not None and prog["completed"] == 1 and prog["score"] == 88.0

            err = record_mistake(conn, "word", bundle.words[0]["id"])
            assert err["mistakes_count"] == 1
            assert len(list_errors(conn)) == 1

            expected_days = compute_interval_days(err["mistakes_count"])
            assert expected_days == 1
            rev = schedule_review(conn, "word", bundle.words[0]["id"], err["mistakes_count"])
            assert rev["interval_days"] == 1

            due = get_due_reviews(conn, now_iso="2999-01-01 00:00:00")
            assert len(due) == 1

            print(
                f"TEST PASSED | v={ver} | words={words_cnt} | phrases={phrases_cnt} | "
                f"scenes={scenes_cnt} | links={word_links}/{phrase_links} | "
                f"scene={bundle.code} | score={prog['score']} | due_reviews={len(due)}"
            )
        finally:
            conn.close()
    finally:
        if db_path.exists():
            db_path.unlink()


if __name__ == "__main__":
    run_all_checks()
