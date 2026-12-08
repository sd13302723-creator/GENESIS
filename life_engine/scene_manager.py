import sqlite3
from typing import Any, Dict, List, Optional

from content_catalog.scene_loader import SceneBundle, load_scene_bundle


def list_scenes(conn: sqlite3.Connection) -> List[Dict[str, Any]]:
    rows = conn.execute(
        """
        SELECT s.id, s.code, s.title, s.description,
               COUNT(DISTINCT lws.word_id) AS words_count,
               COUNT(DISTINCT lps.phrase_id) AS phrases_count
        FROM scenes s
        LEFT JOIN links_word_scene lws ON lws.scene_id = s.id
        LEFT JOIN links_phrase_scene lps ON lps.scene_id = s.id
        GROUP BY s.id
        ORDER BY s.id ASC;
        """
    ).fetchall()
    return [dict(r) for r in rows]


def open_scene(conn: sqlite3.Connection, scene_code: str) -> Optional[SceneBundle]:
    return load_scene_bundle(conn, scene_code)


def format_scene_overview(bundle: SceneBundle) -> str:
    lines = [
        f"Сцена: {bundle.title} ({bundle.code})",
        f"Описание: {bundle.description or ''}",
        f"Слов в сцене: {len(bundle.words)} | Фраз: {len(bundle.phrases)} | Уроков: {len(bundle.lessons)}",
        "Примеры слов:",
    ]
    for w in bundle.words[:5]:
        lines.append(f"  - {w['word']} — {w['translation']}")
    lines.append("Примеры фраз:")
    for ph in bundle.phrases[:3]:
        lines.append(f"  - {ph['phrase']} — {ph['translation']}")
    return "\n".join(lines)
