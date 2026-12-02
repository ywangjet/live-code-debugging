def redact_emails(text: str) -> str:
    """Replace every email address in ``text`` with the token ``[EMAIL]``.

    Applied to ticket text before it is sent to an external LLM.
    """
    raise NotImplementedError("part 3 of the interview")
