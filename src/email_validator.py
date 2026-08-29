def is_valid_email(email):
    """Validate an email address using basic validation rules."""

    if not isinstance(email, str):
        return False

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if not username or not domain:
        return False

    if "." not in domain:
        return False

    return True
def get_email_parts(email):
    """Return username and domain from a valid email."""

    if not is_valid_email(email):
        return None

    return email.split("@")
