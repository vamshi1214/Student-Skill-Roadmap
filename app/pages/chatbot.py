import reflex as rx
from app.states.chatbot_state import ChatbotState, Message


def message_bubble(message: Message) -> rx.Component:
    is_user = message["role"] == "user"
    return rx.el.div(
        rx.el.div(
            rx.markdown(
                message["content"], class_name="prose prose-sm max-w-none text-white"
            ),
            class_name=rx.cond(
                is_user,
                "p-3 rounded-2xl bg-violet-600 shadow-md",
                "p-3 rounded-2xl bg-gray-600 shadow-md",
            ),
        ),
        class_name=rx.cond(
            is_user, "flex justify-end w-full", "flex justify-start w-full"
        ),
    )


def quick_action_button(text: str, prompt: str) -> rx.Component:
    return rx.el.button(
        text,
        on_click=lambda: ChatbotState.handle_quick_action(prompt),
        class_name="px-3 py-1.5 text-sm font-medium text-violet-700 bg-violet-100 rounded-full hover:bg-violet-200 transition-colors",
    )


def chatbot() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.icon("arrow-left", class_name="w-4 h-4 mr-2"),
                    "Back to Dashboard",
                    href="/dashboard",
                    class_name="flex items-center text-violet-600 font-semibold mb-6 hover:underline",
                ),
                rx.el.h1(
                    "AI Career Companion",
                    class_name="text-4xl font-extrabold text-gray-800",
                ),
                rx.el.p(
                    "Your personal AI mentor for doubts, career advice, and more.",
                    class_name="text-lg text-gray-600 mt-2 mb-8",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.cond(
                            ChatbotState.is_loading_history,
                            rx.el.div(
                                rx.spinner(class_name="text-violet-500"),
                                class_name="flex justify-center items-center h-full",
                            ),
                            rx.foreach(ChatbotState.chat_history, message_bubble),
                        ),
                        id="chat-history",
                        class_name="flex-grow h-[50vh] overflow-y-auto p-6 space-y-6 scroll-smooth border border-gray-200 rounded-2xl bg-gray-50",
                    ),
                    rx.el.form(
                        rx.el.input(
                            placeholder="Ask me anything... e.g., 'What is a REST API?'",
                            name="chat_input",
                            class_name="flex-grow px-4 py-3 border-2 border-gray-300 rounded-full focus:outline-none focus:ring-2 focus:ring-violet-500 transition-colors disabled:bg-gray-100",
                            disabled=ChatbotState.is_processing,
                            default_value=ChatbotState.current_message,
                            key=ChatbotState.chat_history.length().to_string(),
                        ),
                        rx.el.button(
                            rx.cond(
                                ChatbotState.is_processing,
                                rx.spinner(class_name="text-white"),
                                rx.icon("send-horizontal", class_name="w-5 h-5"),
                            ),
                            type="submit",
                            class_name="p-3 bg-violet-600 text-white rounded-full hover:bg-violet-700 disabled:bg-violet-300 transition-colors shadow-md",
                            disabled=ChatbotState.is_processing,
                        ),
                        on_submit=lambda form_data: ChatbotState.send_message(
                            form_data
                        ),
                        prevent_default=True,
                        class_name="flex items-center gap-4 mt-6",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Suggested actions:",
                            class_name="text-sm font-medium text-gray-500 mb-2",
                        ),
                        rx.el.div(
                            quick_action_button(
                                "Explain a concept",
                                "Explain the concept of 'Polymorphism' in OOP.",
                            ),
                            quick_action_button(
                                "Debug my code",
                                """Can you help me debug this Python code? It's not working:


def add(a, b):
  return a - b
""",
                            ),
                            quick_action_button(
                                "Career advice",
                                "What are some good career paths for a Computer Science student interested in AI?",
                            ),
                            quick_action_button(
                                "Project ideas",
                                "Give me some beginner-friendly project ideas using Python.",
                            ),
                            class_name="flex flex-wrap gap-2",
                        ),
                        class_name="mt-6",
                    ),
                    class_name="flex flex-col h-full",
                ),
                class_name="max-w-4xl w-full mx-auto p-8 bg-white rounded-2xl shadow-2xl border border-gray-100",
            ),
            class_name="w-full px-4 py-12 flex justify-center",
        ),
        class_name="min-h-screen w-full bg-gradient-to-br from-blue-50 via-white to-violet-50 font-['Inter']",
        on_mount=ChatbotState.load_chat_history,
    )