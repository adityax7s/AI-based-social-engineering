# AI based social engineering detector.


A beginner-friendly, rule-based classroom demo that checks a message for common social engineering warning signs. Paste a message, run the check, and see its risk label, score, and matched phrases.

This version uses readable Python rules. It does **not** use a trained AI model or report detection accuracy. It is suitable for a short class demonstration and for learning how text checks work.

## Start on Windows

Install **Python 3.12**, then double-click **START.bat** in this folder. On the first run, it creates a local `.venv` and installs the dependencies. That first setup needs internet access.

Open **http://127.0.0.1:8502** if the browser does not open automatically. Keep the terminal open while using the app. Press **Ctrl+C** in the terminal to stop it.

You can also start it manually from this folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py --server.port 8502
```

If you already have an active Python environment, the two commands are:

```text
pip install -r requirements.txt
python -m streamlit run app.py --server.port 8502
```

## Understand the code

| File | What it does |
| --- | --- |
| `app.py` | Shows the sample messages, input box, and results |
| `detector.py` | Finds phrases, calculates the score, and chooses a label |
| `requirements.txt` | Lists the Python dependencies |
| `START.bat` | Prepares the environment and starts the app on Windows |
| `DEMO.md` | Provides a 60-second demo and five viva answers |

The app passes your text to `analyze_message()` in `detector.py`. This function checks phrase patterns, counts each matching category once, and returns `label`, `score`, and a `signals` list. Each signal contains its name, points, and matched phrases. Messages can contain up to 3,000 characters.

| Category | Points |
| --- | ---: |
| Urgency | 10 |
| Fear | 20 |
| Authority | 10 |
| Credential request | 40 |
| Reward lure | 15 |
| Payment request | 35 |

A credential or payment request combined with urgency, fear, authority, or a reward lure adds **15 extra points**. The score is capped at **95**. Repeating the same category does not add its weight again. Context checks skip some negated requests, such as “never share your OTP.”

| Score | Label |
| --- | --- |
| 0–34 | Safe |
| 35–64 | Suspicious |
| 65–95 | Manipulative |

For example, “Share your OTP immediately” matches a credential request (40) and urgency (10). Their interaction adds 15, giving **65: Manipulative**.

## Limits

The score is a rule total, **not a probability**. “Safe” means these rules found no strong signals; it does not prove that the message is trustworthy. Legitimate messages can trigger rules, and unfamiliar scam wording can escape them.

This version checks English text only. It does not verify senders, inspect websites, or analyze images and audio. It has no batch upload, model training, or benchmark evaluation. Message analysis runs locally without an external AI service.

