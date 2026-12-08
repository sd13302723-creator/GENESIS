from dataclasses import dataclass
from typing import Dict, List


@dataclass
class SpeechMapBlock:
    code: str
    color_label_ru: str
    role_name: str
    formula_ru: str
    examples: List[str]
    anti_example: str
    explanation_ru: str

    def format_card(self) -> str:
        ex_str = ", ".join(self.examples)
        return (
            f"[{self.color_label_ru} · {self.role_name}] ({self.code})\n"
            f"Формула: {self.formula_ru}\n"
            f"Примеры: {ex_str}\n"
            f"Антипример: {self.anti_example}\n"
            f"Пояснение: {self.explanation_ru}"
        )


SPEECH_MAP_BLOCKS: Dict[str, SpeechMapBlock] = {
    "subject": SpeechMapBlock(
        code="subject",
        color_label_ru="ЗЕЛЁНЫЙ",
        role_name="SUBJECT (Кто / что действует)",
        formula_ru="Подлежащее ставится перед глаголом",
        examples=["I", "You", "We", "They"],
        anti_example="Me / Him want to check in.",
        explanation_ru="В базовом утверждении всегда указываем, кто совершает действие (I, you, we, they).",
    ),
    "verb": SpeechMapBlock(
        code="verb",
        color_label_ru="СИНИЙ",
        role_name="VERB (Действие / глагол)",
        formula_ru="Глагол стоит сразу после подлежащего и меняется по времени",
        examples=["work", "study", "confirm", "order"],
        anti_example="I to work / I working every day.",
        explanation_ru="В Present Simple с I/you/we/they берём начальную форму глагола без 'to' и без '-ing' для привычки.",
    ),
    "object": SpeechMapBlock(
        code="object",
        color_label_ru="ЖЁЛТЫЙ",
        role_name="OBJECT (На что направлено действие)",
        formula_ru="Дополнение ставится после глагола",
        examples=["English", "a reservation", "the bill", "details"],
        anti_example="I confirm reservation need.",
        explanation_ru="Сначала называем действие, затем — объект или уточнение, к которому оно относится.",
    ),
}


def get_speech_map_blocks() -> List[SpeechMapBlock]:
    return list(SPEECH_MAP_BLOCKS.values())
