from email.utils import parseaddr

AUTOMATED_SENDERS = {"no-reply", "noreply", "mailer-daemon", "postmaster"}


def skip_reason(message, own_address: str) -> str | None:
    sender = parseaddr(message.from_ or "")[1].lower()
    if not sender:
        return "no sender"
    if sender == own_address.lower():
        return "from our own address"
    if sender.split("@")[0] in AUTOMATED_SENDERS:
        return "automated sender"
    # If the message exposes headers, add your auto-submitted and
    # precedence checks here
    return None
