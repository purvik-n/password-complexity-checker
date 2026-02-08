import re

def check_password_strength(password):
    """
    Evaluates the strength of a password based on several criteria.

    Args:
        password (str): The password to evaluate.

    Returns:
        dict: A dictionary containing:
            - score (int): The calculated strength score.
            - max_score (int): The maximum possible score.
            - rating (str): 'Weak', 'Medium', or 'Strong'.
            - feedback (list): A list of strings describing met criteria.
            - suggestions (list): A list of strings describing missing criteria.
    """
    score = 0
    max_score = 5
    feedback = []
    suggestions = []

    # Criteria 1: Length
    if len(password) >= 8:
        score += 1
        feedback.append("Length is at least 8 characters.")
    else:
        suggestions.append("Increase length to at least 8 characters.")

    # Criteria 2: Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
        feedback.append("Contains uppercase letters.")
    else:
        suggestions.append("Add uppercase letters (A-Z).")

    # Criteria 3: Lowercase
    if re.search(r"[a-z]", password):
        score += 1
        feedback.append("Contains lowercase letters.")
    else:
        suggestions.append("Add lowercase letters (a-z).")

    # Criteria 4: Numbers
    if re.search(r"\d", password):
        score += 1
        feedback.append("Contains numbers.")
    else:
        suggestions.append("Add numbers (0-9).")

    # Criteria 5: Special Characters
    if re.search(r"[ !@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1
        feedback.append("Contains special characters.")
    else:
        suggestions.append("Add special characters (e.g., !@#$%).")

    # Determine Rating
    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Medium"
    else:
        rating = "Strong"

    return {
        "score": score,
        "max_score": max_score,
        "rating": rating,
        "feedback": feedback,
        "suggestions": suggestions
    }
