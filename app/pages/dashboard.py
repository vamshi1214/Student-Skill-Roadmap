import reflex as rx
from app.states.dashboard_state import DashboardState


def _profile_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=f"https://api.dicebear.com/9.x/notionists/svg?seed={DashboardState.student_data.get('email', 'default')}",
                class_name="w-20 h-20 rounded-full border-4 border-white shadow-lg",
            ),
            rx.el.div(
                rx.el.h2(
                    DashboardState.student_data.get("name", "Student"),
                    class_name="text-2xl font-bold text-gray-800",
                ),
                rx.el.p(
                    DashboardState.student_data.get("branch", ""),
                    class_name="text-gray-600",
                ),
                rx.el.p(
                    DashboardState.student_data.get("year", ""),
                    class_name="text-gray-600",
                ),
                class_name="ml-4",
            ),
            class_name="flex items-center",
        ),
        rx.el.div(
            rx.el.p("Skill Level", class_name="text-sm text-gray-500"),
            rx.el.span(
                DashboardState.student_data.get("skill_level", "Beginner"),
                class_name="px-3 py-1 text-sm font-semibold rounded-full bg-violet-100 text-violet-700",
            ),
            class_name="text-center",
        ),
        class_name="flex items-center justify-between p-6 bg-white rounded-2xl shadow-lg border border-gray-100",
    )


def _module_card(module: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    module.get("difficulty"),
                    class_name=rx.cond(
                        module.get("difficulty") == "Beginner",
                        "px-2 py-1 text-xs font-semibold rounded-full bg-green-100 text-green-700",
                        rx.cond(
                            module.get("difficulty") == "Intermediate",
                            "px-2 py-1 text-xs font-semibold rounded-full bg-yellow-100 text-yellow-700",
                            "px-2 py-1 text-xs font-semibold rounded-full bg-red-100 text-red-700",
                        ),
                    ),
                ),
                class_name="flex justify-end",
            ),
            rx.el.h3(
                module.get("title"), class_name="text-xl font-bold text-gray-800 mt-2"
            ),
            rx.el.p(module.get("description"), class_name="text-gray-600 mt-2 h-20"),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    class_name="bg-violet-500 h-2 rounded-full transition-all duration-500",
                    style={
                        "width": f"{DashboardState.student_data.get('module_progress', {}).get(module.get('id', ''), 0)}%"
                    },
                ),
                class_name="w-full bg-gray-200 rounded-full h-2 mt-4",
            ),
            rx.el.a(
                rx.el.button(
                    "Start Learning",
                    class_name="w-full mt-4 bg-violet-600 text-white font-semibold py-2 px-4 rounded-lg hover:bg-violet-700 transition-colors",
                ),
                href=f"/module/{module['id']}",
            ),
            class_name="mt-auto pt-4",
        ),
        class_name="flex flex-col p-6 bg-white rounded-2xl shadow-lg border border-gray-100 hover:shadow-xl transition-shadow",
    )


def _chatbot_cta() -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon("message-circle-question", class_name="w-8 h-8 text-white"),
            rx.el.div(
                rx.el.h3("Have a Question?", class_name="text-xl font-bold text-white"),
                rx.el.p(
                    "Ask our AI Companion anything! From debugging code to career advice.",
                    class_name="text-violet-100",
                ),
            ),
            rx.el.button(
                "Open Chat",
                class_name="ml-auto bg-white text-violet-700 font-semibold py-2 px-4 rounded-lg hover:bg-gray-100 transition-colors",
            ),
            class_name="flex items-center gap-6 p-6 bg-violet-600 rounded-2xl shadow-lg hover:shadow-xl transition-shadow cursor-pointer",
        ),
        href="/chatbot",
        class_name="mt-10 block",
    )


def dashboard() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.cond(
                DashboardState.is_loading,
                rx.el.div(
                    rx.spinner(class_name="text-violet-500", size="3"),
                    rx.el.p(
                        "Loading your personalized dashboard...",
                        class_name="mt-4 text-gray-600",
                    ),
                    class_name="flex flex-col items-center justify-center min-h-screen",
                ),
                rx.el.div(
                    rx.el.h1(
                        f"Welcome back, {DashboardState.student_data.get('name', 'Student')}!",
                        class_name="text-4xl font-bold text-gray-800 mb-6",
                    ),
                    _profile_card(),
                    rx.el.div(
                        rx.el.h2(
                            "Your Recommended Learning Path",
                            class_name="text-3xl font-bold text-gray-800 mt-10 mb-6",
                        ),
                        rx.el.div(
                            rx.foreach(
                                DashboardState.recommended_modules, _module_card
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
                        ),
                    ),
                    _chatbot_cta(),
                    class_name="max-w-7xl w-full mx-auto",
                ),
            ),
            class_name="w-full px-4 py-12",
        ),
        class_name="min-h-screen w-full bg-gradient-to-br from-blue-50 via-white to-violet-50 font-['Inter']",
        on_mount=DashboardState.fetch_student_data,
    )