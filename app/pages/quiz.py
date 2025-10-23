import reflex as rx
from app.states.quiz_state import QuizState


def option_card(option: dict, question_index: int, option_index: int) -> rx.Component:
    is_selected = QuizState.selected_answers.get(question_index) == option_index
    return rx.el.div(
        rx.el.p(option["text"], class_name="font-medium text-gray-800"),
        on_click=lambda: QuizState.select_answer(option_index, option["score"]),
        class_name=rx.cond(
            is_selected,
            "w-full p-4 border-2 border-violet-500 bg-violet-100 rounded-lg cursor-pointer transform scale-105 transition-all duration-200 shadow-lg",
            "w-full p-4 border border-gray-200 bg-white rounded-lg cursor-pointer hover:shadow-md hover:border-gray-400 transition-all duration-200",
        ),
    )


def question_card() -> rx.Component:
    return rx.el.div(
        rx.el.p(
            "Domain: ",
            rx.el.span(
                QuizState.current_question.get("domain", ""),
                class_name="font-semibold text-violet-600 bg-violet-100 px-2 py-1 rounded-md",
            ),
            class_name="text-sm text-gray-500 mb-4",
        ),
        rx.el.h2(
            QuizState.current_question.get("question", ""),
            class_name="text-2xl font-bold text-gray-800 mb-6",
        ),
        rx.el.div(
            rx.foreach(
                QuizState.current_question.get("options", []),
                lambda option, index: option_card(
                    option, QuizState.current_question_index, index
                ),
            ),
            class_name="flex flex-col gap-4",
        ),
        class_name="w-full max-w-2xl p-8 bg-white rounded-2xl shadow-xl transition-all duration-500",
        key=QuizState.current_question_index.to_string(),
    )


def quiz_completion_view() -> rx.Component:
    return rx.el.div(
        rx.cond(
            QuizState.is_processing,
            rx.el.div(
                rx.spinner(class_name="text-violet-500", size="3"),
                rx.el.p("Analyzing your results...", class_name="mt-4 text-gray-600"),
                class_name="flex flex-col items-center justify-center h-full",
            ),
            rx.el.div(
                rx.el.h2("", class_name="text-3xl font-bold text-green-600 mb-4"),
                rx.el.p(
                    QuizState.motivational_message, class_name="text-lg text-gray-700"
                ),
                rx.el.button(
                    "View My Dashboard ",
                    on_click=rx.redirect("/dashboard"),
                    class_name="mt-8 bg-violet-600 text-white font-semibold py-3 px-6 rounded-lg hover:bg-violet-700 transition-all duration-300 shadow-md",
                ),
                class_name="text-center",
            ),
        ),
        class_name="w-full max-w-2xl p-8 bg-white rounded-2xl shadow-xl text-center",
    )


def quiz() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Skill Self-Assessment",
                    class_name="text-4xl font-bold text-gray-800",
                ),
                rx.el.p(
                    "Let's find out where you stand. Answer honestly for the best recommendations.",
                    class_name="text-gray-600 mt-2",
                ),
                class_name="text-center mb-10",
            ),
            rx.cond(
                QuizState.quiz_completed,
                quiz_completion_view(),
                rx.el.div(
                    rx.el.div(
                        rx.el.div(
                            rx.el.p(
                                f"Question {QuizState.current_question_index + 1}/{QuizState.questions.length()}",
                                class_name="text-sm font-medium text-gray-700",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    class_name="bg-violet-500 h-2 rounded-full",
                                    style={"width": f"{QuizState.progress}%"},
                                ),
                                class_name="w-full bg-gray-200 rounded-full h-2",
                            ),
                            class_name="w-full mb-6",
                        ),
                        question_card(),
                        rx.el.p(
                            QuizState.motivational_message,
                            class_name="text-center mt-6 text-violet-600 font-semibold animate-pulse",
                        ),
                        class_name="flex flex-col items-center w-full",
                    )
                ),
            ),
            class_name="flex flex-col items-center justify-center w-full px-4",
        ),
        class_name="min-h-screen w-full bg-gradient-to-br from-violet-50 via-white to-blue-50 flex items-center justify-center py-12 font-['Inter']",
    )