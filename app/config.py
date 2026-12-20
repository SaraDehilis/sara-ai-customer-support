from dotenv import load_dotenv
from pydantic_settings import BaseSettings

# Load .env into the environment, so Pydantic AI also finds ANTHROPIC_API_KEY.
load_dotenv()


class Settings(BaseSettings):
    agentmail_api_key: str
    agentmail_inbox_id: str
    database_url: str
    classifier_model: str = "google:gemini-3.5-flash-lite"
    agent_model: str = "google:gemini-4-hydrogen"
    dashboard_username: str = "admin"
    dashboard_password: str = ""


settings = Settings()