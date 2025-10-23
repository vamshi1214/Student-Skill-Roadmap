import reflex as rx
from app.components.registration_form import registration_form
from app.pages.quiz import quiz
from app.pages.dashboard import dashboard
from app.pages.module_detail import module_detail
from app.pages.chatbot import chatbot


def index() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Welcome to your AI Career Companion",
                    class_name="text-4xl md:text-5xl font-extrabold text-gray-800 mb-4 text-center tracking-tight",
                ),
                rx.el.p(
                    "We'll guide you from your first year to your dream placement. Let's begin!",
                    class_name="text-lg md:text-xl text-gray-600 mb-12 text-center max-w-2xl mx-auto",
                ),
                registration_form(),
                class_name="flex flex-col items-center justify-center w-full px-4",
            ),
            class_name="min-h-screen w-full bg-gradient-to-br from-violet-50 via-white to-blue-50 flex items-center justify-center py-12",
        ),
        class_name="font-['Inter'] bg-white",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)
app.add_page(quiz, route="/quiz")
app.add_page(dashboard, route="/dashboard")
app.add_page(chatbot, route="/chatbot")
app.add_page(module_detail, route="/module/[module_id]")