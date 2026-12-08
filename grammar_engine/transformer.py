from dataclasses import dataclass
from typing import Dict, List


DEFAULT_VERBS: List[str] = [
    "start",
    "build",
    "choose",
    "plan",
    "cook",
    "travel",
    "learn",
    "check",
    "work",
]

VERB_RU: Dict[str, str] = {
    "start": "начинать",
    "build": "строить / создавать",
    "choose": "выбирать",
    "plan": "планировать",
    "cook": "готовить еду",
    "travel": "путешествовать",
    "learn": "изучать",
    "check": "проверять",
    "work": "работать",
}

IRREGULAR_PAST: Dict[str, str] = {
    "go": "went",
    "come": "came",
    "see": "saw",
    "eat": "ate",
    "drink": "drank",
    "have": "had",
    "do": "did",
    "make": "made",
    "take": "took",
    "get": "got",
    "give": "gave",
    "buy": "bought",
    "think": "thought",
    "know": "knew",
    "say": "said",
    "write": "wrote",
    "read": "read",
    "speak": "spoke",
}


@dataclass
class SpeechCard:
    tense: str
    role_code: str
    color_label: str
    sentence_en: str
    changed_part: str
    diff_note_ru: str
    grammar_tag: str


def _past_form(verb: str) -> str:
    v = verb.strip().lower()
    if v in IRREGULAR_PAST:
        return IRREGULAR_PAST[v]
    if v.endswith("e"):
        return f"{v}d"
    if len(v) >= 3 and v[-1] not in "aeiouwy" and v[-2] in "aeiou" and v[-3] not in "aeiou":
        return f"{v}{v[-1]}ed"
    if v.endswith("y") and len(v) >= 2 and v[-2] not in "aeiou":
        return f"{v[:-1]}ied"
    return f"{v}ed"


def build_speech_flow(verb: str = "start") -> List[SpeechCard]:
    v = verb.strip().lower()
    past_v = _past_form(v)
    verb_meaning = VERB_RU.get(v, v)

    return [
        SpeechCard(
            tense="Present Simple",
            role_code="question",
            color_label="Синий · Вопрос",
            sentence_en=f"Do you {v}?",
            changed_part=f"Do you {v}",
            diff_note_ru=f"Вспомогательный Do в начале вопроса к собеседнику, глагол в начальной форме ({v} — {verb_meaning}).",
            grammar_tag="Настоящее время · Present Simple · Вопросительная форма",
        ),
        SpeechCard(
            tense="Present Simple",
            role_code="affirmative_answer",
            color_label="Зелёный · Утверждение",
            sentence_en=f"Yes, I {v}.",
            changed_part=f"I {v}",
            diff_note_ru=f"Прямой утвердительный ответ от лица 'я' с глаголом в настоящем времени ({v}).",
            grammar_tag="Настоящее время · Present Simple · Утвердительная форма",
        ),
        SpeechCard(
            tense="Present Simple",
            role_code="negative_answer",
            color_label="Красный · Отрицание",
            sentence_en=f"No, I don't {v}.",
            changed_part=f"don't {v}",
            diff_note_ru=f"Отрицание строится через don't, основной глагол остаётся в начальной форме ({v}).",
            grammar_tag="Настоящее время · Present Simple · Отрицательная форма",
        ),
        SpeechCard(
            tense="Past Simple",
            role_code="question",
            color_label="Синий · Вопрос",
            sentence_en=f"Did you {v}?",
            changed_part=f"Did you {v}",
            diff_note_ru=f"Вспомогательный Did переносит вопрос в прошлое, глагол остаётся в начальной форме ({v}).",
            grammar_tag="Прошедшее время · Past Simple · Вопросительная форма",
        ),
        SpeechCard(
            tense="Past Simple",
            role_code="affirmative_answer",
            color_label="Зелёный · Утверждение",
            sentence_en=f"Yes, I {past_v}.",
            changed_part=f"I {past_v}",
            diff_note_ru=f"В утвердительном ответе глагол принимает форму прошедшего времени ({past_v}).",
            grammar_tag="Прошедшее время · Past Simple · Утвердительная форма",
        ),
        SpeechCard(
            tense="Past Simple",
            role_code="negative_answer",
            color_label="Красный · Отрицание",
            sentence_en=f"No, I didn't {v}.",
            changed_part=f"didn't {v}",
            diff_note_ru=f"Отрицание через didn't возвращает смысловой глагол в начальную форму ({v}).",
            grammar_tag="Прошедшее время · Past Simple · Отрицательная форма",
        ),
        SpeechCard(
            tense="Future Simple",
            role_code="question",
            color_label="Синий · Вопрос",
            sentence_en=f"Will you {v}?",
            changed_part=f"Will you {v}",
            diff_note_ru=f"Показатель будущего времени Will ставится перед подлежащим, глагол в начальной форме ({v}).",
            grammar_tag="Будущее время · Future Simple · Вопросительная форма",
        ),
        SpeechCard(
            tense="Future Simple",
            role_code="affirmative_answer",
            color_label="Зелёный · Утверждение",
            sentence_en=f"Yes, I will {v}.",
            changed_part=f"will {v}",
            diff_note_ru=f"Утвердительный ответ о будущем строится с помощью will + {v}.",
            grammar_tag="Будущее время · Future Simple · Утвердительная форма",
        ),
        SpeechCard(
            tense="Future Simple",
            role_code="negative_answer",
            color_label="Красный · Отрицание",
            sentence_en=f"No, I won't {v}.",
            changed_part=f"won't {v}",
            diff_note_ru=f"Отрицательный ответ о будущем использует won't (will not) + {v}.",
            grammar_tag="Будущее время · Future Simple · Отрицательная форма",
        ),
    ]
