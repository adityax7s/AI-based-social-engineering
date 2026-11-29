# 60-second class demo

Start the app before presenting. Keep these three messages ready to paste.

**0–10 seconds: Introduce the project.**

“SignalGuard Simple checks messages for common warning signs. This beginner version uses Python rules, so every score is easy to explain.”

**10–25 seconds: Show a strong warning.**

Paste and analyze:

```text
Share your OTP immediately.
```

“The credential request adds 40 points. Urgency adds 10, and their combination adds 15. The total is 65, so the label is Manipulative.”

**25–35 seconds: Show the middle label.**

Paste and analyze:

```text
Please send your OTP.
```

“This request scores 40. It is Suspicious, even without urgent language.”

**35–50 seconds: Show why context matters.**

Paste and analyze:

```text
Never share your OTP with anyone.
```

“This is a safety reminder. The detector recognizes the negated request and does not count it as asking for a secret.”

**50–60 seconds: Explain the limit.**

“The score is a rule total, not a probability of fraud. A low score does not guarantee safety. This project demonstrates basic text analysis; a trained model and broader evaluation would be future work.”

## Five viva answers

**1. What does the project do?**

It finds warning phrases in a message, adds category scores, and shows a label with the matched phrases.

**2. Is this machine learning?**

No. This simple version uses rules written in Python. It does not learn from a dataset or load a trained model.

**3. How is the score calculated?**

Each matching category adds its weight once. A credential or payment request combined with pressure adds 15 extra points. The total is capped at 95. Scores below 35 are Safe, 35–64 are Suspicious, and 65 or more are Manipulative.

**4. Why does “never share your OTP” receive a different result?**

The detector checks nearby negation so some safety advice is not counted as a credential request. This context handling is limited and can still make mistakes.

**5. What are the limitations and next steps?**

Rules can miss new wording or flag legitimate messages. The score is not a probability, and there is no measured accuracy claim. A next step would be collecting properly labelled examples, testing errors, and comparing these rules with a trained text classifier.
