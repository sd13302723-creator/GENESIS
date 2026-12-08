from dataclasses import dataclass
from typing import List


MAIN_SECTIONS = [
    ("LIFE", "Жизненные ситуации (18+)"),
    ("GRAMMAR", "Речевая карта и трансформер"),
    ("QUICK KNOWLEDGE", "Числа, даты, меры и UK/US"),
    ("LIVE CONVERSATION", "Живой диалог и практика"),
    ("MY ENGLISH", "Прогресс, ошибки и повторения"),
]


@dataclass
class HomeButtonSpec:
    code: str
    title_ru: str
    color_name_ru: str
    requires_text_label: bool = True


def build_home_buttons() -> List[HomeButtonSpec]:
    palette = [
        ("LIFE", "Жизненные ситуации", "Зелёный"),
        ("GRAMMAR", "Речевая карта и глаголы", "Синий"),
        ("QUICK KNOWLEDGE", "Числа, даты, меры и UK/US", "Жёлтый"),
        ("LIVE CONVERSATION", "Живой диалог", "Бирюзовый"),
        ("MY ENGLISH", "Прогресс и ошибки", "Фиолетовый"),
    ]
    return [
        HomeButtonSpec(code=code, title_ru=title, color_name_ru=color, requires_text_label=True)
        for code, title, color in palette
    ]
