import reflex as rx
from app.states.registration_state import RegistrationState


def _form_input(
    label: str, name: str, placeholder: str, input_type: str = "text"
) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-700 mb-1"),
        rx.el.input(
            name=name,
            placeholder=placeholder,
            type=input_type,
            on_change=lambda value: RegistrationState.set_form_field(name, value),
            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent transition-colors",
            default_value=RegistrationState.form_data.get(name, ""),
        ),
        rx.cond(
            RegistrationState.form_errors.contains(name),
            rx.el.p(
                RegistrationState.form_errors[name],
                class_name="text-red-500 text-xs mt-1",
            ),
            None,
        ),
        class_name="w-full",
    )


def _form_select(label: str, name: str, options: list[str]) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-700 mb-1"),
        rx.el.select(
            rx.el.option(f"Select {label.lower()}...", value="", disabled=True),
            rx.foreach(options, lambda option: rx.el.option(option, value=option)),
            name=name,
            on_change=lambda value: RegistrationState.set_form_field(name, value),
            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent transition-colors bg-white appearance-none",
            default_value=RegistrationState.form_data.get(name, ""),
        ),
        rx.cond(
            RegistrationState.form_errors.contains(name),
            rx.el.p(
                RegistrationState.form_errors[name],
                class_name="text-red-500 text-xs mt-1",
            ),
            None,
        ),
        class_name="w-full",
    )


def _form_textarea(label: str, name: str, placeholder: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(label, class_name="block text-sm font-medium text-gray-700 mb-1"),
        rx.el.textarea(
            name=name,
            placeholder=placeholder,
            on_change=lambda value: RegistrationState.set_form_field(name, value),
            class_name="w-full px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent transition-colors min-h-[80px]",
            default_value=RegistrationState.form_data.get(name, ""),
        ),
        class_name="w-full",
    )


def registration_form() -> rx.Component:
    return rx.el.div(
        rx.cond(
            RegistrationState.submission_success,
            rx.el.div(
                rx.el.h3("Welcome! ", class_name="text-2xl font-bold text-green-600"),
                rx.el.p(
                    RegistrationState.submission_message,
                    class_name="mt-2 text-gray-700",
                ),
                rx.el.button(
                    "Take the Skill Quiz ",
                    on_click=rx.redirect("/quiz"),
                    class_name="mt-6 bg-green-600 text-white font-semibold py-2 px-4 rounded-lg hover:bg-green-700 transition-colors",
                ),
                class_name="text-center p-8 bg-green-50 rounded-lg border-2 border-green-200",
            ),
            rx.el.div(
                rx.el.h2(
                    "Join the Journey",
                    class_name="text-3xl font-bold text-gray-800 text-center mb-2",
                ),
                rx.el.p(
                    "Let's get you started on your personalized career path.",
                    class_name="text-gray-600 text-center mb-8",
                ),
                rx.el.form(
                    rx.el.div(
                        _form_input("Full Name", "name", "e.g., Ada Lovelace"),
                        _form_input(
                            "Email Address", "email", "e.g., ada@example.com", "email"
                        ),
                        _form_select("Branch", "branch", RegistrationState.branches),
                        _form_select("Current Year", "year", RegistrationState.years),
                        _form_textarea(
                            "Your Interests",
                            "interests",
                            "e.g., AI, Web Development, Data Science...",
                        ),
                        rx.el.button(
                            rx.cond(
                                RegistrationState.is_submitting,
                                rx.el.div(
                                    rx.spinner(class_name="text-white"),
                                    "Submitting...",
                                    class_name="flex items-center gap-2",
                                ),
                                "Start My Journey 🚀",
                            ),
                            type="submit",
                            disabled=RegistrationState.is_submitting,
                            class_name="w-full bg-violet-600 text-white font-semibold py-3 px-6 rounded-lg hover:bg-violet-700 transition-all duration-300 shadow-md focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-violet-500 disabled:bg-violet-300 disabled:cursor-not-allowed",
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                    ),
                    on_submit=RegistrationState.handle_registration,
                    prevent_default=True,
                ),
                rx.cond(
                    RegistrationState.submission_message
                    & ~RegistrationState.submission_success,
                    rx.el.div(
                        RegistrationState.submission_message,
                        class_name="mt-4 text-center text-red-600 font-medium p-3 bg-red-50 rounded-lg",
                    ),
                    None,
                ),
                class_name="w-full",
            ),
        ),
        class_name="w-full max-w-4xl mx-auto p-8 bg-white rounded-2xl shadow-2xl border border-gray-100",
    )