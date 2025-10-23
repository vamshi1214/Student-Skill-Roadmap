import reflex as rx
from typing import TypedDict
import datetime
import logging
import os
import google.generativeai as genai


class Message(TypedDict):
    role: str
    content: str
    timestamp: str


try:
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        logging.warning("GOOGLE_API_KEY not set. Chatbot will not function.")
        genai.configure(api_key="DUMMY_KEY")
    else:
        genai.configure(api_key=api_key)
except ImportError as e:
    logging.exception(
        f"google-generativeai is not installed. pip install google-generativeai: {e}"
    )


class ChatbotState(rx.State):
    chat_history: list[Message] = []
    current_message: str = ""
    is_processing: bool = False
    is_loading_history: bool = True
    _system_prompt = "You are a friendly AI Career Companion helping B.Tech students learn programming, understand concepts, and prepare for placements. Be encouraging, clear, and provide practical examples."

    @rx.event(background=True)
    async def load_chat_history(self):
        async with self:
            self.is_loading_history = True
        try:
            from app.states.registration_state import RegistrationState
            from app.utils.supabase_client import get_supabase_client

            async with self:
                reg_state = await self.get_state(RegistrationState)
            student_email = reg_state.student_email
            if not student_email:
                logging.warning("No student email, cannot load chat history.")
                async with self:
                    self.is_loading_history = False
                return
            supabase = get_supabase_client()
            response = (
                supabase.table("chat_history")
                .select("role, content, timestamp")
                .eq("student_email", student_email)
                .order("timestamp", desc=False)
                .execute()
            )
            if response.data:
                async with self:
                    self.chat_history = response.data
        except Exception as e:
            logging.exception(f"Error loading chat history: {e}")
        finally:
            async with self:
                self.is_loading_history = False

    @rx.event(background=True)
    async def send_message(self, form_data: dict[str, str]):
        async with self:
            self.current_message = form_data.get("chat_input", "").strip()
            if not self.current_message:
                return
            self.is_processing = True
            user_message = {
                "role": "user",
                "content": self.current_message,
                "timestamp": datetime.datetime.now().isoformat(),
            }
            self.chat_history.append(user_message)
            self.current_message = ""
            yield
        try:
            model = genai.GenerativeModel("gemini-2.5-flash")
            chat = model.start_chat(
                history=[
                    {"role": m["role"], "parts": [m["content"]]}
                    for m in self.chat_history
                ]
            )
            response = await chat.send_message_async(self.chat_history[-1]["content"])
            ai_content = response.text
            async with self:
                ai_message = {
                    "role": "assistant",
                    "content": ai_content,
                    "timestamp": datetime.datetime.now().isoformat(),
                }
                self.chat_history.append(ai_message)
            await self._save_message(user_message)
            await self._save_message(ai_message)
        except Exception as e:
            logging.exception(f"Error with Gemini API or saving chat: {e}")
            error_message = {
                "role": "assistant",
                "content": "Sorry, I'm having trouble connecting. Please try again later.",
                "timestamp": datetime.datetime.now().isoformat(),
            }
            async with self:
                self.chat_history.append(error_message)
        finally:
            async with self:
                self.is_processing = False

    async def _save_message(self, message: Message):
        try:
            from app.states.registration_state import RegistrationState
            from app.utils.supabase_client import get_supabase_client

            reg_state = await self.get_state(RegistrationState)
            student_email = reg_state.student_email
            if not student_email:
                return
            supabase = get_supabase_client()
            supabase.table("chat_history").insert(
                {
                    "student_email": student_email,
                    "role": message["role"],
                    "content": message["content"],
                    "timestamp": message["timestamp"],
                }
            ).execute()
        except Exception as e:
            logging.exception(f"Error saving message to Supabase: {e}")

    @rx.event
    def handle_quick_action(self, prompt: str):
        self.current_message = prompt
        return ChatbotState.send_message