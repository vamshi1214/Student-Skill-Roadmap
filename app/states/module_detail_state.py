import reflex as rx
from typing import TypedDict, cast
import logging
from app.utils.modules import MODULES, Module


class ModuleDetailState(rx.State):
    current_module_id: str = ""
    module: Module | None = None
    is_loading: bool = True
    is_marking_complete: bool = False
    progress: int = 0
    is_completed: bool = False

    @rx.var
    def module_index(self) -> int:
        return next(
            (i for i, m in enumerate(MODULES) if m["id"] == self.current_module_id), -1
        )

    @rx.var
    def prev_module_id(self) -> str | None:
        if self.module_index > 0:
            return MODULES[self.module_index - 1]["id"]
        return None

    @rx.var
    def next_module_id(self) -> str | None:
        if 0 <= self.module_index < len(MODULES) - 1:
            return MODULES[self.module_index + 1]["id"]
        return None

    @rx.event
    def fetch_module_data(self):
        self.is_loading = True
        try:
            self.current_module_id = self.router.page.params.get("module_id", "")
            if self.current_module_id:
                found_module = next(
                    (m for m in MODULES if m["id"] == self.current_module_id), None
                )
                if found_module:
                    self.module = cast(Module, found_module)
                else:
                    logging.warning(
                        f"Module with id {self.current_module_id} not found."
                    )
                    self.module = None
            else:
                logging.warning("No module_id in page params.")
                self.module = None
        except Exception as e:
            logging.exception(f"Error fetching module data: {e}")
            self.module = None
        finally:
            self.is_loading = False

    @rx.event
    def get_progress(self):
        from app.states.dashboard_state import DashboardState

        dashboard_state = yield DashboardState
        self.progress = dashboard_state.student_data.get("module_progress", {}).get(
            self.current_module_id, 0
        )
        self.is_completed = dashboard_state.student_data.get(
            "completed_modules", []
        ).contains(self.current_module_id)

    @rx.event(background=True)
    async def mark_as_complete(self):
        async with self:
            self.is_marking_complete = True
        try:
            from app.states.registration_state import RegistrationState
            from app.states.dashboard_state import DashboardState
            from app.utils.supabase_client import get_supabase_client

            async with self:
                dashboard_state = await self.get_state(DashboardState)
                reg_state = await self.get_state(RegistrationState)
            student_email = reg_state.student_email
            if not student_email:
                logging.error("Cannot mark complete: student email not found.")
                async with self:
                    self.is_marking_complete = False
                return
            completed_modules = list(
                dashboard_state.student_data.get("completed_modules", [])
            )
            if self.current_module_id not in completed_modules:
                completed_modules.append(self.current_module_id)
            module_progress = dict(
                dashboard_state.student_data.get("module_progress", {})
            )
            module_progress[self.current_module_id] = 100
            supabase = get_supabase_client()
            supabase.table("students").update(
                {
                    "completed_modules": completed_modules,
                    "module_progress": module_progress,
                }
            ).eq("email", student_email).execute()
            async with self:
                dashboard_state.student_data["completed_modules"] = completed_modules
                dashboard_state.student_data["module_progress"] = module_progress
                self.is_completed = True
                self.progress = 100
        except Exception as e:
            logging.exception(f"Error marking module as complete: {e}")
        finally:
            async with self:
                self.is_marking_complete = False