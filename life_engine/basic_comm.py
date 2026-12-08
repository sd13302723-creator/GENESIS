from dataclasses import dataclass
from typing import Dict, List


@dataclass
class DialogueTurnItem:
    order: int
    speaker: str
    text_en: str
    grammar_meta: str
    text_ru: str
    tip_ru: str


@dataclass
class LifeScenarioPack:
    category: str
    subcategory: str
    title_ru: str
    intro_ru: str
    key_phrases: List[Dict[str, str]]
    dialogue: List[DialogueTurnItem]
    practice_prompts: List[Dict[str, str]]


def get_greeting_and_smalltalk_scenario() -> LifeScenarioPack:
    return LifeScenarioPack(
        category="BASIC COMMUNICATION",
        subcategory="Приветствия и поддержание разговора",
        title_ru="Знакомство и переход к живому разговору",
        intro_ru=(
            "Учимся не останавливаться на фразе 'Hi, how are you?', а мягко переводить "
            "разговор на текущие дела, планы и интересы."
        ),
        key_phrases=[
            {
                "en": "How is your week going so far?",
                "meta": "Настоящее время · Present Continuous · Вопросительная форма",
                "ru": "Как проходит твоя неделя пока что?",
            },
            {
                "en": "I am working on a new project right now.",
                "meta": "Настоящее время · Present Continuous · Утвердительная форма",
                "ru": "Я сейчас работаю над новым проектом.",
            },
            {
                "en": "What did you do last weekend?",
                "meta": "Прошедшее время · Past Simple · Вопросительная форма",
                "ru": "Что ты делал в прошлые выходные?",
            },
            {
                "en": "I will probably take a short break tomorrow.",
                "meta": "Будущее время · Future Simple · Утвердительная форма",
                "ru": "Я, вероятно, сделаю небольшой перерыв завтра.",
            },
        ],
        dialogue=[
            DialogueTurnItem(
                order=1,
                speaker="Собеседник",
                text_en="Hi! How is your week going so far?",
                grammar_meta="Настоящее время · Present Continuous · Вопросительная форма",
                text_ru="Привет! Как проходит твоя неделя пока что?",
                tip_ru="Отличный вопрос после приветствия, чтобы сразу задать живой темп беседе.",
            ),
            DialogueTurnItem(
                order=2,
                speaker="Ты",
                text_en="Pretty well, thanks. I am learning English step by step.",
                grammar_meta="Настоящее время · Present Continuous · Утвердительная форма",
                text_ru="Довольно неплохо, спасибо. Я учу английский шаг за шагом.",
                tip_ru="Показываем процесс, который идёт сейчас в жизни, а не только сухую отписку 'Fine'.",
            ),
            DialogueTurnItem(
                order=3,
                speaker="Собеседник",
                text_en="That sounds great. What did you practice yesterday?",
                grammar_meta="Прошедшее время · Past Simple · Вопросительная форма",
                text_ru="Звучит отлично. Что ты практиковал вчера?",
                tip_ru="Переводим разговор на вчерашний день с помощью Did + начальная форма глагола.",
            ),
            DialogueTurnItem(
                order=4,
                speaker="Ты",
                text_en="Yesterday I practiced questions and short answers.",
                grammar_meta="Прошедшее время · Past Simple · Утвердительная форма",
                text_ru="Вчера я практиковал вопросы и короткие ответы.",
                tip_ru="В утверждении в Past Simple используем форму прошедшего времени (practiced).",
            ),
            DialogueTurnItem(
                order=5,
                speaker="Собеседник",
                text_en="Will you study again tomorrow?",
                grammar_meta="Будущее время · Future Simple · Вопросительная форма",
                text_ru="Ты будешь заниматься снова завтра?",
                tip_ru="Вопрос о будущем строится через Will перед подлежащим.",
            ),
            DialogueTurnItem(
                order=6,
                speaker="Ты",
                text_en="Yes, I will study for ten minutes in the morning.",
                grammar_meta="Будущее время · Future Simple · Утвердительная форма",
                text_ru="Да, я буду заниматься десять минут утром.",
                tip_ru="Короткий и ясный ответ в будущем времени с will + глагол.",
            ),
        ],
        practice_prompts=[
            {
                "task_ru": "Спроси собеседника, как проходит его неделя сейчас.",
                "expected_en": "How is your week going?",
                "meta": "Настоящее время · Present Continuous · Вопросительная форма",
            },
            {
                "task_ru": "Скажи, что вчера ты практиковал английский.",
                "expected_en": "Yesterday I practiced English.",
                "meta": "Прошедшее время · Past Simple · Утвердительная форма",
            },
            {
                "task_ru": "Скажи, что завтра ты сделаешь перерыв.",
                "expected_en": "Tomorrow I will take a break.",
                "meta": "Будущее время · Future Simple · Утвердительная форма",
            },
        ],
    )
