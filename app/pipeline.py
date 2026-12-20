import hashlib
import logging
import os
from email.utils import parseaddr

from dotenv import load_dotenv
load_dotenv()

from agentmail import AgentMail

from app import db
from app.ai.decide import decide
from app.guards import skip_reason

logger = logging.getLogger(__name__)
MAX_ATTEMPTS = 3

client = AgentMail()  # reads AGENTMAIL_API_KEY
INBOX_ID = os.getenv("AGENTMAIL_INBOX_ID")

PROCESSED_LABEL = "ai-processed"
ESCALATED_LABEL = "needs-human"


def mark_processed(message_id: str) -> None:
    client.inboxes.messages.update(
        inbox_id=INBOX_ID,
        message_id=message_id,
        add_labels=[PROCESSED_LABEL],
        remove_labels=["unread"],
    )


def is_escalated(thread) -> bool:
    # A colleague owns the thread until they remove the label from its messages
    return any(ESCALATED_LABEL in m.labels for m in thread.messages)


def format_thread(thread) -> str:
    lines = []
    for m in thread.messages:
        role = "us" if "sent" in m.labels else "customer"  # AgentMail applies `sent`
        lines.append(f"[{role}] {m.extracted_text or m.text or ''}")
    return "\n\n".join(lines)


def has_attachments(message) -> bool:
    # `attachments` is the array of files on the message
    return bool(message.attachments)



async def handle_message(message_id: str) -> None:
    event = db.start_event(message_id)
    if event is None:
        mark_processed(message_id)
        return
    try:
        status, result = await process(message_id)
        mark_processed(message_id)
        db.finish_event(event["id"], status, result)
        logger.info("%s %s %s", message_id, status, result)
    except Exception as error:
        db.fail_event(event["id"], str(error))
        if event["attempts"] >= MAX_ATTEMPTS:
            mark_processed(message_id)
        raise


async def process(message_id: str) -> tuple[str, dict]:
    message = client.inboxes.messages.get(inbox_id=INBOX_ID, message_id=message_id)

    reason = skip_reason(message, INBOX_ID)
    if reason:
        return "skipped", {"reason": reason}

    sender = parseaddr(message.from_ or "")[1]
    subject = message.subject or ""
    body = message.extracted_text or message.text or ""

    ticket_id = db.upsert_ticket(message.thread_id, sender, subject)
    db.save_message(ticket_id, message_id, "in", sender, body)

    thread = client.threads.get(thread_id=message.thread_id)
    if is_escalated(thread):
        return "skipped", {"reason": "thread is escalated"}

    decision = await decide(format_thread(thread), has_attachments(message))

    # Hash the key, since message ids contain characters a key cannot
    key = "reply-" + hashlib.sha256(f"{INBOX_ID}:{message_id}".encode()).hexdigest()
    sent = client.inboxes.messages.reply(
        inbox_id=INBOX_ID,
        message_id=message_id,
        to=[sender],
        text=decision.reply,
        idempotency_key=key,
    )
    db.save_message(ticket_id, sent.message_id, "out", INBOX_ID, decision.reply)

    if decision.action == "escalate":
        client.inboxes.messages.update(
            inbox_id=INBOX_ID,
            message_id=message_id,
            add_labels=[ESCALATED_LABEL, "escalation"],
        )
        db.update_ticket(ticket_id, "escalated", decision.section, decision.proposed_action)
    else:
        db.update_ticket(ticket_id, "answered", decision.section)
    return "processed", decision.model_dump()
