import reflex as rx
from app.states.module_detail_state import ModuleDetailState


def _resource_link(icon: str, text: str, url: str) -> rx.Component:
    return rx.el.a(
        rx.icon(icon, class_name="w-5 h-5 text-violet-500 mr-3 shrink-0"),
        rx.el.span(text, class_name="truncate"),
        href=url,
        is_external=True,
        class_name="flex items-center p-3 bg-gray-50 rounded-lg hover:bg-gray-100 transition-colors w-full",
    )


def _resource_section(title: str, icon: str, items: rx.Var[list[dict]]) -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            rx.icon(icon, class_name="w-6 h-6 mr-2"),
            title,
            class_name="text-xl font-bold text-gray-800 flex items-center mb-4",
        ),
        rx.el.div(
            rx.foreach(
                items,
                lambda item: _resource_link(item["icon"], item["title"], item["url"]),
            ),
            class_name="grid grid-cols-1 sm:grid-cols-2 gap-4",
        ),
        class_name="p-6 bg-white rounded-2xl shadow-lg border border-gray-100",
    )


def _navigation_buttons() -> rx.Component:
    return rx.el.div(
        rx.cond(
            ModuleDetailState.prev_module_id,
            rx.el.a(
                rx.icon("arrow-left", class_name="w-4 h-4 mr-2"),
                "Previous Module",
                href=f"/module/{ModuleDetailState.prev_module_id}",
                class_name="flex items-center px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300 transition-colors font-semibold",
            ),
            rx.el.div(),
        ),
        rx.cond(
            ModuleDetailState.next_module_id,
            rx.el.a(
                "Next Module",
                rx.icon("arrow-right", class_name="w-4 h-4 ml-2"),
                href=f"/module/{ModuleDetailState.next_module_id}",
                class_name="flex items-center px-4 py-2 bg-violet-600 text-white rounded-lg hover:bg-violet-700 transition-colors font-semibold",
            ),
            rx.el.div(),
        ),
        class_name="flex justify-between mt-10",
    )


def module_detail() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.cond(
                ModuleDetailState.is_loading,
                rx.el.div(
                    rx.spinner(class_name="text-violet-500", size="3"),
                    class_name="flex justify-center items-center min-h-screen",
                ),
                rx.cond(
                    ModuleDetailState.module,
                    rx.el.div(
                        rx.el.a(
                            rx.icon("arrow-left", class_name="w-4 h-4 mr-2"),
                            "Back to Dashboard",
                            href="/dashboard",
                            class_name="flex items-center text-violet-600 font-semibold mb-6 hover:underline",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.h1(
                                    ModuleDetailState.module.get("title"),
                                    class_name="text-4xl font-extrabold text-gray-800",
                                ),
                                rx.el.span(
                                    ModuleDetailState.module.get("difficulty")[0],
                                    class_name="px-3 py-1 text-sm font-semibold rounded-full bg-violet-100 text-violet-700 self-start mt-2 sm:mt-0",
                                ),
                                class_name="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-2",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    rx.el.div(
                                        class_name="bg-green-500 h-2.5 rounded-full transition-all duration-500",
                                        style={
                                            "width": f"{ModuleDetailState.progress}%"
                                        },
                                    ),
                                    class_name="w-full bg-gray-200 rounded-full h-2.5",
                                ),
                                rx.el.button(
                                    rx.cond(
                                        ModuleDetailState.is_completed,
                                        rx.el.div(
                                            rx.icon("square_check", class_name="mr-2"),
                                            "Completed",
                                            class_name="flex items-center",
                                        ),
                                        rx.cond(
                                            ModuleDetailState.is_marking_complete,
                                            rx.el.div(
                                                rx.spinner(class_name="mr-2"),
                                                "Marking...",
                                                class_name="flex items-center",
                                            ),
                                            rx.el.div(
                                                rx.icon("check", class_name="mr-2"),
                                                "Mark as Complete",
                                                class_name="flex items-center",
                                            ),
                                        ),
                                    ),
                                    on_click=ModuleDetailState.mark_as_complete,
                                    disabled=ModuleDetailState.is_completed
                                    | ModuleDetailState.is_marking_complete,
                                    class_name="px-4 py-2 text-sm font-semibold text-white bg-green-600 rounded-lg hover:bg-green-700 disabled:bg-green-300 disabled:cursor-not-allowed transition-colors whitespace-nowrap",
                                ),
                                class_name="flex items-center gap-4 mt-4",
                            ),
                            rx.el.p(
                                ModuleDetailState.module.get("description"),
                                class_name="text-lg text-gray-600 mt-2 mb-8",
                            ),
                        ),
                        rx.el.div(
                            _resource_section(
                                "Learning Resources",
                                "book-open",
                                ModuleDetailState.module.get("resources", {}).get(
                                    "articles", []
                                ),
                            ),
                            _resource_section(
                                "Video Tutorials",
                                "video",
                                ModuleDetailState.module.get("resources", {}).get(
                                    "videos", []
                                ),
                            ),
                            _resource_section(
                                "Practice & Assess",
                                "disc_3",
                                ModuleDetailState.module.get("resources", {}).get(
                                    "assignments", []
                                ),
                            ),
                            _resource_section(
                                "Build Projects",
                                "box",
                                ModuleDetailState.module.get("resources", {}).get(
                                    "projects", []
                                ),
                            ),
                            class_name="grid grid-cols-1 lg:grid-cols-2 gap-8",
                        ),
                        _navigation_buttons(),
                        class_name="max-w-7xl w-full mx-auto",
                    ),
                    rx.el.div(
                        rx.el.h2("Module not found.", class_name="text-2xl font-bold"),
                        rx.el.a("Go back to dashboard", href="/dashboard"),
                        class_name="text-center",
                    ),
                ),
            ),
            class_name="w-full px-4 py-12",
        ),
        class_name="min-h-screen w-full bg-gradient-to-br from-blue-50 via-white to-violet-50 font-['Inter']",
        on_mount=[ModuleDetailState.fetch_module_data, ModuleDetailState.get_progress],
    )