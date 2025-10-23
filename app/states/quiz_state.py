import reflex as rx
from typing import TypedDict, Literal
import asyncio
from app.states.registration_state import RegistrationState
from app.utils.supabase_client import get_supabase_client
import logging


class QuizOption(TypedDict):
    text: str
    score: int


class QuizQuestion(TypedDict):
    question: str
    options: list[QuizOption]
    domain: str


SkillLevel = Literal["Beginner", "Intermediate", "Advanced"]
QUIZ_QUESTIONS: list[QuizQuestion] = [
    {
        "question": "What does HTML stand for?",
        "domain": "Web Development",
        "options": [
            {"text": "HyperText Markup Language", "score": 1},
            {"text": "High-Level Text Machine Language", "score": 0},
            {"text": "Hyperlink and Text Markup Language", "score": 0},
        ],
    },
    {
        "question": "Which of the following is a CSS framework?",
        "domain": "Web Development",
        "options": [
            {"text": "React", "score": 0},
            {"text": "Tailwind CSS", "score": 1},
            {"text": "Node.js", "score": 0},
        ],
    },
    {
        "question": "What is the primary purpose of a 'for' loop in Python?",
        "domain": "Data Science",
        "options": [
            {"text": "To declare a function", "score": 0},
            {"text": "To handle errors", "score": 0},
            {"text": "To iterate over a sequence", "score": 1},
        ],
    },
    {
        "question": "What is 'machine learning'?",
        "domain": "AI/ML",
        "options": [
            {
                "text": "Teaching computers to learn from data without being explicitly programmed",
                "score": 1,
            },
            {"text": "A type of computer hardware", "score": 0},
            {"text": "A new programming language", "score": 0},
        ],
    },
    {
        "question": "Which language is commonly used for Android app development?",
        "domain": "Mobile Development",
        "options": [
            {"text": "Swift", "score": 0},
            {"text": "Kotlin", "score": 1},
            {"text": "C#", "score": 0},
        ],
    },
    {
        "question": "What is a 'primary key' in a database?",
        "domain": "Backend Development",
        "options": [
            {"text": "A key to open the database server room", "score": 0},
            {"text": "A unique identifier for a record", "score": 1},
            {"text": "The main password for the database", "score": 0},
        ],
    },
    {
        "question": "What does API stand for?",
        "domain": "General Tech",
        "options": [
            {"text": "Application Programming Interface", "score": 1},
            {"text": "Automated Program Interaction", "score": 0},
            {"text": "Applied Programming aInstance", "score": 0},
        ],
    },
    {
        "question": "What is Git used for?",
        "domain": "DevOps",
        "options": [
            {"text": "To write code", "score": 0},
            {"text": "Version control", "score": 1},
            {"text": "To deploy applications", "score": 0},
        ],
    },
    {
        "question": "What is 'cloud computing'?",
        "domain": "Cloud",
        "options": [
            {"text": "Storing data on your personal computer", "score": 0},
            {"text": "Delivering computing services over the internet", "score": 1},
            {"text": "A type of weather forecasting", "score": 0},
        ],
    },
]


class QuizState(rx.State):
    questions: list[QuizQuestion] = QUIZ_QUESTIONS
    current_question_index: int = 0
    selected_answers: dict[int, int] = {}
    total_score: int = 0
    quiz_completed: bool = False
    is_processing: bool = False
    motivational_message: str = ""

    @rx.var
    def current_question(self) -> QuizQuestion | None:
        if self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None

    @rx.var
    def progress(self) -> int:
        return int(self.current_question_index / len(self.questions) * 100)

    def _get_motivational_message(self):
        messages = [
            "Great start! Keep the momentum going! ",
            "You're doing awesome! ",
            "Halfway there! You've got this! ",
            "Keep pushing, you're almost there! ",
            "Amazing effort! Just a few more to go! ",
            "You're a star! ",
        ]
        if self.current_question_index < len(messages):
            self.motivational_message = messages[self.current_question_index]
        else:
            self.motivational_message = "You're on fire! "

    @rx.event
    def select_answer(self, option_index: int, score: int):
        self.selected_answers[self.current_question_index] = option_index
        yield

        @rx.event
        async def pause():
            await asyncio.sleep(0.5)

        yield pause
        yield QuizState.next_question

    @rx.event
    def next_question(self):
        if self.current_question_index < len(self.questions) - 1:
            self.current_question_index += 1
            self._get_motivational_message()
        else:
            return QuizState.submit_quiz

    def _calculate_score(self):
        self.total_score = 0
        for i, question in enumerate(self.questions):
            if i in self.selected_answers:
                selected_option_index = self.selected_answers[i]
                self.total_score += question["options"][selected_option_index]["score"]

    def _determine_skill_level(self) -> SkillLevel:
        if self.total_score <= 3:
            return "Beginner"
        elif self.total_score <= 6:
            return "Intermediate"
        else:
            return "Advanced"

    @rx.event
    async def submit_quiz(self):
        self.is_processing = True
        self.quiz_completed = True
        self._calculate_score()
        skill_level = self._determine_skill_level()
        try:
            reg_state = await self.get_state(RegistrationState)
            student_email = reg_state.student_email
            if not student_email:
                logging.error("No student email found to submit quiz results.")
                self.motivational_message = (
                    "Could not find your registration. Please start over."
                )
                self.is_processing = False
                return
            supabase = get_supabase_client()
            supabase.table("students").update(
                {"quiz_score": self.total_score, "skill_level": skill_level}
            ).eq("email", student_email).execute()
            self.motivational_message = f"Quiz Complete! Your score is {self.total_score}. You are at a {skill_level} level!"
        except Exception as e:
            logging.exception(f"Error submitting quiz: {e}")
            self.motivational_message = (
                "An error occurred while saving your results. Please try again."
            )
        finally:
            self.is_processing = False