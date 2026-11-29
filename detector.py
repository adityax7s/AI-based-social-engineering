"""A small, explainable rule detector for a classroom demonstration.

This is not trained AI. Its score is a sum of warning signs, not a probability
of fraud. It only reads text and never opens links or contacts other services.
"""

import re


# A regular expression describes the words or phrases we want to find.
URGENCY = (
    r"\b(urgent|urgently|immediately|right now|act now|final notice|"
    r"within (\d+|one|two) (minutes?|hours?))\b"
)
FEAR = (
    r"\b(account (will be |is |has been )?(blocked|suspended|closed)|"
    r"block your account|legal action|arrest|disconnected|lose your money)\b"
)
AUTHORITY = (
    r"\b(bank support|bank manager|bank official|RBI|police officer|"
    r"government officer|IT support|customer care)\b"
)
CREDENTIAL_REQUEST = (
    r"\b(share|send|provide|enter|give|tell|submit|confirm)\b"
    r"[^.!?;\n]{0,50}?\b(OTP|PIN|password|CVV|verification code|"
    r"security code|bank details|card details)\b"
)
REWARD_LURE = (
    r"\b(you (have )?won|lottery winner|claim (your |a |the )?"
    r"(prize|reward|cashback)|free gift|guaranteed returns|double your money)\b"
)
PAYMENT_REQUEST = (
    r"\b(pay|send|transfer|deposit|buy)\b[^.!?;\n]{0,40}?"
    r"\b(money|fee|funds|rupees|INR|Rs|payment|gift cards?)\b|"
    r"\bpay (now|immediately)\b"
)

# Each category adds points only once, even if it appears many times.
RULES = [
    ("Urgency", 10, URGENCY),
    ("Fear", 20, FEAR),
    ("Authority", 10, AUTHORITY),
    ("Credential request", 40, CREDENTIAL_REQUEST),
    ("Reward lure", 15, REWARD_LURE),
    ("Payment request", 35, PAYMENT_REQUEST),
]
REQUESTS = {"Credential request", "Payment request"}
PRESSURE = {"Urgency", "Fear", "Authority", "Reward lure"}


def is_warning_advice(message, start):
    """Recognize simple advice such as 'never share your OTP'."""
    before_request = message[max(0, start - 60):start]
    # A new sentence or 'but' ends the earlier advice. This means an advisory
    # cannot hide a later request: 'Never share OTP. Send your password now.'
    clauses = re.split(
        r"[.!?;\n]|\b(but|however|instead)\b", before_request,
        flags=re.IGNORECASE,
    )
    current_clause = clauses[-1]
    negative_words = r"\b(never|do not|don't|don’t|must not|should not|avoid)"
    return bool(re.search(
        negative_words + r"\s+(ever\s+)?$", current_clause,
        flags=re.IGNORECASE,
    ))


def analyze_message(message: str) -> dict:
    """Return a label, a 0–95 score, and the phrases behind each warning sign."""
    if not isinstance(message, str):
        raise TypeError("Message must be text.")
    if not message.strip():
        raise ValueError("Please enter a message.")
    if len(message) > 3000:
        raise ValueError("Please use 3,000 characters or fewer.")

    signals = []
    for name, points, pattern in RULES:
        matches = []
        for match in re.finditer(pattern, message, flags=re.IGNORECASE):
            if name in REQUESTS and is_warning_advice(message, match.start()):
                continue
            phrase = match.group(0)
            if phrase not in matches:
                matches.append(phrase)
        if matches:
            signals.append({"name": name, "points": points, "matches": matches})

    score = sum(signal["points"] for signal in signals)
    found_names = {signal["name"] for signal in signals}
    # Asking for a secret or payment while applying pressure adds extra risk.
    if found_names & REQUESTS and found_names & PRESSURE:
        score += 15
    score = min(score, 95)

    if score < 35:
        label = "Safe"
    elif score < 65:
        label = "Suspicious"
    else:
        label = "Manipulative"

    # 'Safe' means these rules found no strong signals. It is not a guarantee.
    return {"label": label, "score": score, "signals": signals}
