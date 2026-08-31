def is_valid_email(email):
    """Validate an email address using combined validation rules."""

    if not isinstance(email, str):
        return False

    email = email.strip()

    if email.count("@") != 1:
        return False

    username, domain = email.split("@")

    if len(username) < 3:
        return False

    if not domain:
        return False

    if "." not in domain:
        return False

    return True
