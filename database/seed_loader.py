from typing import Dict
import sqlite3
from typing import List, Tuple

SEED_WORDS: List[Tuple[str, str, str, str]] = [
    ("schedule", "расписание / график", "A2", "planning"),
    ("appointment", "встреча / запись", "A2", "planning"),
    ("deadline", "срок / дедлайн", "B1", "work"),
    ("decision", "решение", "A2", "communication"),
    ("option", "вариант", "A2", "choice"),
    ("price", "цена", "A1", "shopping"),
    ("receipt", "чек", "A2", "shopping"),
    ("refund", "возврат средств", "B1", "shopping"),
    ("reservation", "бронирование", "A2", "hotel"),
    ("check-in", "заселение / регистрация", "A2", "hotel"),
    ("receipt_item", "позиция в счёте", "B1", "restaurant"),
    ("bill", "счёт", "A2", "restaurant"),
    ("order", "заказ / заказывать", "A1", "restaurant"),
    ("experience", "опыт", "A2", "job_interview"),
    ("skill", "навык", "A2", "job_interview"),
    ("requirement", "требование", "B1", "job_interview"),
    ("salary", "зарплата", "A2", "job_interview"),
    ("offer", "предложение", "A2", "work"),
    ("agreement", "договорённость / соглашение", "B1", "communication"),
    ("clarify", "уточнять", "B1", "communication"),
    ("confirm", "подтверждать", "A2", "communication"),
    ("cancel", "отменять", "A2", "planning"),
    ("postpone", "переносить (на позже)", "B1", "planning"),
    ("arrive", "прибывать / приезжать", "A1", "travel"),
    ("depart", "отправляться / уезжать", "B1", "travel"),
    ("delay", "задержка / задерживать", "A2", "travel"),
    ("luggage", "багаж", "A2", "travel"),
    ("ticket", "билет", "A1", "travel"),
    ("address", "адрес", "A1", "basic"),
    ("contact", "контакт / связываться", "A2", "communication"),
    ("message", "сообщение", "A1", "communication"),
    ("question", "вопрос", "A1", "communication"),
    ("answer", "ответ / отвечать", "A1", "communication"),
    ("problem", "проблема", "A1", "daily"),
    ("solution", "решение (задачи)", "A2", "daily"),
    ("advice", "совет", "A2", "communication"),
    ("habit", "привычка", "A2", "daily"),
    ("routine", "распорядок / рутина", "A2", "daily"),
    ("focus", "фокус / сосредотачиваться", "A2", "work"),
    ("progress", "прогресс", "A2", "learning"),
    ("mistake", "ошибка", "A1", "learning"),
    ("practice", "практика / практиковать", "A1", "learning"),
    ("improve", "улучшать", "A2", "learning"),
    ("explain", "объяснять", "A2", "communication"),
    ("understand", "понимать", "A1", "communication"),
    ("prepare", "готовить / готовиться", "A2", "work"),
    ("manage", "управлять / справляться", "B1", "work"),
    ("afford", "позволить себе (по бюджету)", "B1", "shopping"),
    ("recommend", "рекомендовать", "A2", "daily"),
    ("available", "доступный / свободный", "A2", "planning"),
]

SEED_PHRASES: List[Tuple[str, str]] = [
    ("How is your week going so far?", "Как проходит твоя неделя пока что?"),
    ("Can we clarify a few details?", "Можем уточнить несколько деталей?"),
    ("I need to confirm my reservation.", "Мне нужно подтвердить бронь."),
    ("What is the total amount?", "Какая общая сумма?"),
    ("Can I pay by card?", "Можно оплатить картой?"),
    ("Do you have a quiet table?", "У вас есть тихий столик?"),
    ("Could we get the bill, please?", "Можно счёт, пожалуйста?"),
    ("I would like to check in.", "Я хотел бы заселиться."),
    ("My flight is delayed.", "Мой рейс задерживается."),
    ("Where is the nearest station?", "Где ближайшая станция?"),
    ("I have experience in this field.", "У меня есть опыт в этой сфере."),
    ("Let us discuss the next steps.", "Давайте обсудим следующие шаги."),
    ("Can we reschedule for tomorrow?", "Можем перенести на завтра?"),
    ("I am not sure about this option.", "Я не уверен насчёт этого варианта."),
    ("That makes a lot of sense.", "В этом есть большой смысл."),
    ("Let me double-check that.", "Дай мне это перепроверить."),
    ("I will send you a message later.", "Я отправлю тебе сообщение позже."),
    ("What do you recommend here?", "Что вы здесь рекомендуете?"),
    ("I cannot afford that right now.", "Я не могу себе это позволить прямо сейчас."),
    ("Thanks for the clear explanation.", "Спасибо за понятное объяснение."),
]


def seed_words_and_phrases(conn: sqlite3.Connection) -> Tuple[int, int]:
    cleaned_words = [
        (
            "item" if w == "receipt_item" else w,
            tr,
            lvl,
            cat,
        )
        for (w, tr, lvl, cat) in SEED_WORDS
    ]
    conn.executemany(
        """
        INSERT OR IGNORE INTO words (word, translation, level, category)
        VALUES (?, ?, ?, ?);
        """,
        cleaned_words,
    )
    conn.executemany(
        """
        INSERT OR IGNORE INTO phrases (phrase, translation)
        VALUES (?, ?);
        """,
        SEED_PHRASES,
    )
    conn.commit()
    words_count = conn.execute("SELECT COUNT(*) FROM words;").fetchone()[0]
    phrases_count = conn.execute("SELECT COUNT(*) FROM phrases;").fetchone()[0]
    return words_count, phrases_count


SEED_SCENES: List[Tuple[str, str, str]] = [
    (
        "meeting_people",
        "Знакомство и общение",
        "Как завязать разговор, представиться, обсудить дела и перейти к живому диалогу.",
    ),
    (
        "shopping",
        "Покупки и оплата",
        "Уточнение цены, вариантов, оплаты, чека и возврата в магазине или онлайн.",
    ),
    (
        "restaurant",
        "Кафе и ресторан",
        "Выбор столика, заказ блюд, уточнение деталей, рекомендации и оплата счёта.",
    ),
    (
        "hotel",
        "Отель и заселение",
        "Подтверждение брони, заселение, вопросы по условиям проживания и выезду.",
    ),
    (
        "job_interview",
        "Собеседование и работа",
        "Рассказ об опыте и навыках, вопросы о задачах, сроках и условиях.",
    ),
]


def seed_scenes(conn: sqlite3.Connection) -> int:
    conn.executemany(
        """
        INSERT OR IGNORE INTO scenes (code, title, description)
        VALUES (?, ?, ?);
        """,
        SEED_SCENES,
    )
    rows = conn.execute("SELECT id, code, title FROM scenes ORDER BY id;").fetchall()
    for row in rows:
        scene_id = row["id"]
        title = row["title"]
        existing = conn.execute(
            "SELECT id FROM lessons WHERE scene_id = ? AND lesson_order = 1;",
            (scene_id,),
        ).fetchone()
        if existing is None:
            cur = conn.execute(
                "INSERT INTO lessons (scene_id, title, lesson_order) VALUES (?, ?, 1);",
                (scene_id, f"Базовый разбор: {title}"),
            )
            lesson_id = cur.lastrowid
        else:
            lesson_id = existing["id"]
        conn.execute(
            """
            INSERT OR IGNORE INTO links_scene_lesson (scene_id, lesson_id)
            VALUES (?, ?);
            """,
            (scene_id, lesson_id),
        )
    conn.commit()
    return conn.execute("SELECT COUNT(*) FROM scenes;").fetchone()[0]


SCENE_WORD_MAP: Dict[str, List[str]] = {
    "meeting_people": [
        "schedule", "appointment", "decision", "option", "agreement",
        "clarify", "confirm", "address", "contact", "message",
        "question", "answer", "advice", "explain", "understand",
    ],
    "shopping": [
        "price", "receipt", "refund", "item", "order",
        "option", "decision", "afford", "recommend", "available",
    ],
    "restaurant": [
        "item", "bill", "order", "price", "recommend",
        "available", "question", "answer", "problem", "solution",
    ],
    "hotel": [
        "reservation", "check-in", "arrive", "depart", "delay",
        "luggage", "ticket", "address", "confirm", "cancel",
        "postpone", "available", "problem", "solution",
    ],
    "job_interview": [
        "experience", "skill", "requirement", "salary", "offer",
        "deadline", "schedule", "focus", "progress", "manage",
        "prepare", "explain", "understand", "question", "answer",
    ],
}

SCENE_PHRASE_MAP: Dict[str, List[str]] = {
    "meeting_people": [
        "How is your week going so far?",
        "Can we clarify a few details?",
        "Can we reschedule for tomorrow?",
        "I am not sure about this option.",
        "That makes a lot of sense.",
        "I will send you a message later.",
    ],
    "shopping": [
        "What is the total amount?",
        "Can I pay by card?",
        "I cannot afford that right now.",
        "What do you recommend here?",
        "Let me double-check that.",
    ],
    "restaurant": [
        "Do you have a quiet table?",
        "Could we get the bill, please?",
        "What do you recommend here?",
        "What is the total amount?",
        "Can I pay by card?",
    ],
    "hotel": [
        "I need to confirm my reservation.",
        "I would like to check in.",
        "Can we reschedule for tomorrow?",
        "Where is the nearest station?",
        "My flight is delayed.",
    ],
    "job_interview": [
        "I have experience in this field.",
        "Let us discuss the next steps.",
        "Can we clarify a few details?",
        "Thanks for the clear explanation.",
        "That makes a lot of sense.",
    ],
}


def seed_scene_links(conn: sqlite3.Connection) -> Tuple[int, int]:
    scene_rows = conn.execute("SELECT id, code FROM scenes;").fetchall()
    scene_id_by_code = {row["code"]: row["id"] for row in scene_rows}

    word_rows = conn.execute("SELECT id, word FROM words;").fetchall()
    word_id_by_text = {row["word"]: row["id"] for row in word_rows}

    phrase_rows = conn.execute("SELECT id, phrase FROM phrases;").fetchall()
    phrase_id_by_text = {row["phrase"]: row["id"] for row in phrase_rows}

    for scene_code, word_list in SCENE_WORD_MAP.items():
        scene_id = scene_id_by_code.get(scene_code)
        if scene_id is None:
            continue
        for w in word_list:
            word_id = word_id_by_text.get(w)
            if word_id is not None:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO links_word_scene (word_id, scene_id)
                    VALUES (?, ?);
                    """,
                    (word_id, scene_id),
                )

    for scene_code, phrase_list in SCENE_PHRASE_MAP.items():
        scene_id = scene_id_by_code.get(scene_code)
        if scene_id is None:
            continue
        for ph in phrase_list:
            phrase_id = phrase_id_by_text.get(ph)
            if phrase_id is not None:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO links_phrase_scene (phrase_id, scene_id)
                    VALUES (?, ?);
                    """,
                    (phrase_id, scene_id),
                )

    conn.commit()
    word_links_cnt = conn.execute("SELECT COUNT(*) FROM links_word_scene;").fetchone()[0]
    phrase_links_cnt = conn.execute("SELECT COUNT(*) FROM links_phrase_scene;").fetchone()[0]
    return word_links_cnt, phrase_links_cnt
