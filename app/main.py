import os
from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, Request, BackgroundTasks
from pydantic import BaseModel
from agentmail import AsyncAgentMail
from app.pipeline import handle_message

client = AsyncAgentMail()  # reads AGENTMAIL_API_KEY

client.inboxes.webhooks.create(
    inbox_id=os.getenv("AGENTMAIL_INBOX_ID"),
    url="https://sara-ai-customer-support.fastapicloud.dev/webhooks",
    event_types=["message.received"],
)

AGENTMAIL_INBOX_ID = os.getenv("AGENTMAIL_INBOX_ID")

processed_event_ids = set()  # use a database or cache in production

app = FastAPI()


async def process_email(message: dict):
    await handle_message(message["message_id"])
    print(f"From: {message.get('from_') or message.get('from')}")
    print(f"Subject: {message.get('subject')}")
    print(f"Body: {message.get('text')}")


@app.post("/webhooks")
async def handle_webhook(request: Request, background_tasks: BackgroundTasks):
    payload = await request.json()

    # Deliveries are at least once, so skip events you already handled
    if payload["event_id"] in processed_event_ids:
        return {"status": "ok"}
    processed_event_ids.add(payload["event_id"])

    # Only process incoming mail (ignores message.sent, which would cause reply loops)
    if payload["event_type"] == "message.received":
        message = payload["message"]
        if message["inbox_id"] == AGENTMAIL_INBOX_ID:
            # Respond 200 immediately, do the work in the background
            background_tasks.add_task(process_email, message)

    return {"status": "ok"}


class SendEmailRequest(BaseModel):
    to: str
    subject: str
    body: str


@app.post("/send-email")
async def send_email(request: SendEmailRequest):
    await client.inboxes.messages.send(
        inbox_id=AGENTMAIL_INBOX_ID,
        to=[request.to],
        subject=request.subject,
        text=request.body,
    )
    return {"status": "email sent"}


@app.get("/")
def root():
    return {"status": "listening for webhooks"}
