import reflex as rx
from typing import TypedDict
import logging
from app.states.registration_state import RegistrationState
from app.utils.supabase_client import get_supabase_client
from app.utils.modules import MODULES, Module


class StudentData(TypedDict):
    name: str
    email: str
    branch: str
    year: str
    interests: str
    quiz_score: int
    skill_level: str
    module_progress: dict[str, int]
    completed_modules: list[str]


class DashboardState(rx.State):
    student_data: StudentData = {
        "name": "",
        "email": "",
        "branch": "",
        "year": "",
        "interests": "",
        "quiz_score": 0,
        "skill_level": "Beginner",
        "module_progress": {},
        "completed_modules": [],
    }
    recommended_modules: list[Module] = []
    is_loading: bool = True

    @rx.event
    async def fetch_student_data(self):
        self.is_loading = True
        try:
            reg_state = await self.get_state(RegistrationState)
            student_email = reg_state.student_email
            if not student_email:
                logging.warning("No student email found, cannot fetch dashboard data.")
                self.is_loading = False
                return
            supabase = get_supabase_client()
            response = (
                supabase.table("students")
                .select("*")
                .eq("email", student_email)
                .single()
                .execute()
            )
            if response.data:
                self.student_data = response.data
                self._recommend_modules()
            else:
                logging.error(f"No student data found for email: {student_email}")
        except Exception as e:
            logging.exception(f"Error fetching student data: {e}")
        finally:
            self.is_loading = False

    def _recommend_modules(self):
        skill_level = self.student_data.get("skill_level", "Beginner")
        interests = self.student_data.get("interests", "").lower()
        branch = self.student_data.get("branch", "").lower()
        recommended = []
        for module in MODULES:
            if skill_level in module["difficulty"]:
                domain = module["domain"].lower()
                if any(
                    (interest in interests for interest in domain.split("/"))
                ) or any((br in branch for br in domain.split("/"))):
                    recommended.append(module)
        if not recommended:
            for module in MODULES:
                if "Beginner" in module["difficulty"]:
                    recommended.append(module)
        self.recommended_modules = recommended[:3]