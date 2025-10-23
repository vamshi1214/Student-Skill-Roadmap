import reflex as rx
from typing import TypedDict
from app.utils.supabase_client import get_supabase_client
import logging


class Student(TypedDict):
    name: str
    email: str
    branch: str
    year: str
    interests: str
    module_progress: dict[str, int]
    completed_modules: list[str]


class RegistrationState(rx.State):
    student_email: str = ""
    form_data: dict[str, str] = {}
    form_errors: dict[str, str] = {}
    is_submitting: bool = False
    submission_success: bool = False
    submission_message: str = ""
    branches: list[str] = [
        "Computer Science",
        "Information Technology",
        "Electronics & Communication",
        "Mechanical",
        "Civil",
        "Electrical",
    ]
    years: list[str] = ["1st Year", "2nd Year", "3rd Year", "4th Year"]

    @rx.event
    def set_form_field(self, field: str, value: str):
        self.form_data[field] = value
        if field in self.form_errors:
            self.form_errors.pop(field, None)

    def _validate_form(self) -> bool:
        self.form_errors = {}
        if not self.form_data.get("name", "").strip():
            self.form_errors["name"] = "Name is required."
        if not self.form_data.get("email", "").strip():
            self.form_errors["email"] = "Email is required."
        elif "@" not in self.form_data.get("email", ""):
            self.form_errors["email"] = "Please enter a valid email."
        if not self.form_data.get("branch"):
            self.form_errors["branch"] = "Please select your branch."
        if not self.form_data.get("year"):
            self.form_errors["year"] = "Please select your year."
        return not self.form_errors

    @rx.event(background=True)
    async def handle_registration(self):
        async with self:
            if not self._validate_form():
                return
            self.is_submitting = True
            self.submission_message = ""
            self.submission_success = False
        try:
            supabase = get_supabase_client()
            student_data: Student = {
                "name": self.form_data.get("name", "").strip(),
                "email": self.form_data.get("email", "").strip(),
                "branch": self.form_data.get("branch", ""),
                "year": self.form_data.get("year", ""),
                "interests": self.form_data.get("interests", "").strip(),
                "module_progress": {},
                "completed_modules": [],
            }
            response = (
                supabase.table("students")
                .select("id")
                .eq("email", student_data["email"])
                .execute()
            )
            if response.data:
                async with self:
                    self.student_email = student_data["email"]
                    self.submission_success = True
                    self.submission_message = "Welcome back! Let's assess your skills."
                return
            supabase.table("students").insert(student_data).execute()
            async with self:
                self.student_email = student_data["email"]
                self.submission_success = True
                self.submission_message = "Registration successful! Welcome aboard! "
                self.form_data = {}
        except Exception as e:
            logging.exception(f"Registration error: {e}")
            async with self:
                self.submission_message = (
                    "An unexpected error occurred. Please try again."
                )
        finally:
            async with self:
                self.is_submitting = False