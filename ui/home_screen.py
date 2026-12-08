from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class SectionButton:
    code: str
    title: str
    subtitle_ru: str
    color_hex: str
    color_label_ru: str


def get_home_sections() -> List[SectionButton]:
    return [
        SectionButton(
            code="life",
            title="LIFE",
            subtitle_ru="Живые сцены: кафе, отель, покупки",
            color_hex="#1E6091",
            color_label_ru="Синий цвет",
        ),
        SectionButton(
            code="grammar",
            title="GRAMMAR",
            subtitle_ru="Карта речи и разбор времён",
            color_hex="#2D6A4F",
            color_label_ru="Зелёный цвет",
        ),
        SectionButton(
            code="quick_knowledge",
            title="QUICK KNOWLEDGE",
            subtitle_ru="Быстрые слова, фразы и повторения",
            color_hex="#B5651D",
            color_label_ru="Тёплый янтарный цвет",
        ),
        SectionButton(
            code="live_conversation",
            title="LIVE CONVERSATION",
            subtitle_ru="Диалоги и ответы по ситуации",
            color_hex="#6D597A",
            color_label_ru="Фиолетовый цвет",
        ),
        SectionButton(
            code="my_english",
            title="MY ENGLISH",
            subtitle_ru="Мой прогресс и ошибки",
            color_hex="#3D405B",
            color_label_ru="Тёмно-серый цвет",
        ),
    ]


def build_kivy_app():
    from kivy.app import App
    from kivy.uix.boxlayout import BoxLayout
    from kivy.uix.button import Button
    from kivy.uix.label import Label

    sections = get_home_sections()

    class GenesisHomeApp(App):
        def build(self):
            root = BoxLayout(orientation="vertical", padding=16, spacing=12)
            root.add_widget(
                Label(
                    text="GENESIS — 18+",
                    size_hint_y=None,
                    height=60,
                    bold=True,
                )
            )
            for sec in sections:
                btn = Button(
                    text=f"{sec.title}\n{sec.subtitle_ru} [{sec.color_label_ru}]",
                    size_hint_y=None,
                    height=96,
                )
                root.add_widget(btn)
            return root

    return GenesisHomeApp()
