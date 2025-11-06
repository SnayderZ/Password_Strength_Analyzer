import re
import random
import string
import bcrypt

def analyze_password(password):
    score = 0
    feedback = []

    # Longitud
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("❌ Muy corta: usa al menos 8 caracteres.")

    # Mayúsculas y minúsculas
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("⚠️ Usa mayúsculas y minúsculas.")

    # Números
    if re.search(r'\d', password):
        score += 1
    else:
        feedback.append("⚠️ Añade números.")

    # Símbolos
    if re.search(r'[@$!%*?&#]', password):
        score += 1
    else:
        feedback.append("⚠️ Añade símbolos especiales (@, #, $, etc).")

    # Hash (simulamos encriptación segura)
    hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    # Resultado
    if score >= 5:
        strength = "Muy fuerte 💪"
    elif score >= 3:
        strength = "Moderada 🟡"
    else:
        strength = "Débil 🔴"

    return {
        "strength": strength,
        "feedback": feedback,
        "hash": hashed
    }

def generate_strong_password(length=12):
    chars = string.ascii_letters + string.digits + "@$!%*?&#"
    return ''.join(random.choice(chars) for _ in range(length))
