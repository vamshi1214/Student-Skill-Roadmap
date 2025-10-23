import os
import reflex as rx
from supabase import create_client, Client


class SupabaseClient:
    _client: Client | None = None

    @classmethod
    def get_client(cls) -> Client:
        if cls._client is None:
            supabase_url = os.getenv("SUPABASE_URL")
            supabase_key = os.getenv("SUPABASE_KEY")
            if not supabase_url or not supabase_key:
                raise ValueError(
                    "Supabase URL and Key must be set in environment variables."
                )
            cls._client = create_client(supabase_url, supabase_key)
        return cls._client


def get_supabase_client() -> Client:
    return SupabaseClient.get_client()