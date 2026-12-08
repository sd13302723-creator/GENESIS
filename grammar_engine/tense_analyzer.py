from dataclasses import dataclass
from typing import Dict


@dataclass
class GrammarBreakdown:
    sentence_en: str
    sentence_ru: str
    tense_label: str
    structure_label: str
    form_label: str
    changed_part: str
    explanation_ru: str

    def format_standard(self) -> str:
        return (
            f"{self.sentence_en}\n"
            f"({self.tense_label} · {self.structure_label} · {self.form_label})\n"
            f"{self.sentence_ru}\n"
            f"Что изменилось / пояснение: [{self.changed_part}] — {self.explanation_ru}"
        )


FUTURE_PATTERNS: Dict[str, GrammarBreakdown] = {
    "will_affirmative": GrammarBreakdown(
        sentence_en="I will call you tonight.",
        sentence_ru="Я позвоню тебе сегодня вечером.",
        tense_label="Будущее время",
        structure_label="Future Simple (will + V1)",
        form_label="Утвердительная форма",
        changed_part="will call",
        explanation_ru="Показатель will выражает спонтанное решение, обещание или прогноз без заранее согласованного плана.",
    ),
    "will_negative": GrammarBreakdown(
        sentence_en="I won't forget you.",
        sentence_ru="Я не забуду тебя.",
        tense_label="Будущее время",
        structure_label="Future Simple (will not / won't + V1)",
        form_label="Отрицательная форма",
        changed_part="won't forget",
        explanation_ru="Отрицательная форма will not (сокращённо won't) перед начальной формой глагола.",
    ),
    "will_question": GrammarBreakdown(
        sentence_en="Will you help me tomorrow?",
        sentence_ru="Ты поможешь мне завтра?",
        tense_label="Будущее время",
        structure_label="Future Simple (Will + подлежащее + V1)",
        form_label="Вопросительная форма",
        changed_part="Will you help",
        explanation_ru="Вспомогательный глагол Will выносится перед подлежащим.",
    ),
    "going_to": GrammarBreakdown(
        sentence_en="I am going to start a new course next month.",
        sentence_ru="Я собираюсь начать новый курс в следующем месяце.",
        tense_label="Будущее время",
        structure_label="Be going to (намерение / план)",
        form_label="Утвердительная форма",
        changed_part="am going to start",
        explanation_ru="Используется для заранее задуманного намерения или плана (не путать со спонтанным решением на will).",
    ),
    "present_continuous_future": GrammarBreakdown(
        sentence_en="We are meeting the teacher at 5 PM.",
        sentence_ru="Мы встречаемся с преподавателем в 17:00.",
        tense_label="Будущее время",
        structure_label="Present Continuous (договорённость на будущее)",
        form_label="Утвердительная форма",
        changed_part="are meeting",
        explanation_ru="Форма be + V-ing применяется для уже согласованной договорённости или встречи с конкретным временем/условием.",
    ),
    "present_simple_schedule": GrammarBreakdown(
        sentence_en="The train leaves at 8:00 AM.",
        sentence_ru="Поезд отправляется в 8:00 утра.",
        tense_label="Будущее время по расписанию",
        structure_label="Present Simple (расписание / график)",
        form_label="Утвердительная форма",
        changed_part="leaves",
        explanation_ru="Настоящее простое время используется для фиксированных расписаний транспорта, занятий и программ.",
    ),
}


def get_future_breakdown(pattern_key: str) -> GrammarBreakdown:
    if pattern_key not in FUTURE_PATTERNS:
        available = ", ".join(sorted(FUTURE_PATTERNS.keys()))
        raise KeyError(f"Unknown pattern_key '{pattern_key}'. Available: {available}")
    return FUTURE_PATTERNS[pattern_key]


CORE_TENSE_PATTERNS: Dict[str, GrammarBreakdown] = {
    "present_simple_routine": GrammarBreakdown(
        sentence_en="I check my schedule every morning.",
        sentence_ru="Я проверяю своё расписание каждое утро.",
        tense_label="Настоящее время",
        structure_label="Present Simple (регулярное действие / привычка)",
        form_label="Утвердительная форма",
        changed_part="check",
        explanation_ru="Для регулярных действий и привычек с I/you/we/they используем базовую форму глагола.",
    ),
    "past_simple_completed": GrammarBreakdown(
        sentence_en="We confirmed the reservation yesterday.",
        sentence_ru="Мы подтвердили бронь вчера.",
        tense_label="Прошедшее время",
        structure_label="Past Simple (завершённое действие в прошлом)",
        form_label="Утвердительная форма",
        changed_part="confirmed",
        explanation_ru="Для завершённого действия в прошлом используем форму прошедшего времени глагола (или V2 для неправильных).",
    ),
}


def get_tense_breakdown(pattern_key: str) -> GrammarBreakdown:
    if pattern_key in CORE_TENSE_PATTERNS:
        return CORE_TENSE_PATTERNS[pattern_key]
    return get_future_breakdown(pattern_key)
