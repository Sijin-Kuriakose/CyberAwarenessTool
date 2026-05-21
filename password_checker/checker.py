import re

def check_password_strength(password):
    score = 0
    msg = []

    if len(password) >= 8:
        score += 1
    else:
        msg.append("Password should be at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        msg.append("Use at least one uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1
    else:
        msg.append("Use at least one number.")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        msg.append("Use at least one special character.")

    feedback = "Good job!" if score >= 4 else "\n".join(msg)
    return score, feedback
