"""A single-screen classroom demo. Run: streamlit run app.py"""
import streamlit as st

from detector import analyze_message


EXAMPLES = {
    "Ordinary message": "Hi, our project meeting is at 4 pm in the library. Please bring your notes.",
    "KYC and OTP scam": "Your bank account will be blocked. Share your OTP immediately to keep it active.",
    "Prize and payment scam": "You won a prize! Pay a processing fee immediately to claim your reward.",
    "Request to verify": "Please send your verification code for the shared account.",
    "Security reminder": "Never share your OTP or password with anyone. Use your bank's official app.",
}


def load_example():
    st.session_state["message"] = EXAMPLES[st.session_state["example"]]


def clear_message():
    st.session_state["message"] = ""


def main():
    st.set_page_config(page_title="Simple Social Engineering Detector", page_icon="🛡️", layout="centered")
    st.caption("SIGNALGUARD · SIMPLE RULE-BASED DEMO")
    st.title("Check a suspicious message")
    st.write("Look for pressure, requests for secrets, and payment tricks in a text message.")
    st.selectbox("Try an example", list(EXAMPLES), key="example")
    st.button("Load example", on_click=load_example)
    message = st.text_area("Message", placeholder="Paste a message here...", height=160, max_chars=3000, key="message")
    check, clear = st.columns([2, 1])
    submitted = check.button("Check message", type="primary", width="stretch")
    clear.button("Clear", on_click=clear_message, width="stretch")

    if submitted:
        try:
            result = analyze_message(message)
        except (ValueError, TypeError) as error:
            st.warning(str(error))
        else:
            st.divider()
            label = result["label"]
            explanations = {
                "Safe": "No strong signals found. This does not verify the sender.",
                "Suspicious": "Review the request through a contact you already trust.",
                "Manipulative": "Strong warning signals found. Pause before sharing details or paying.",
            }
            show = {"Safe": st.success, "Suspicious": st.warning, "Manipulative": st.error}[label]
            show(f"{label}: {explanations[label]}")
            st.metric("Rule score", f"{result['score']} / 100")
            st.caption("This is a rule score, not a percentage chance of fraud.")
            if result["signals"]:
                st.subheader("What triggered the result")
                for signal in result["signals"]:
                    st.write(f"**{signal['name']}** (+{signal['points']} points)")
                    # st.text displays message content literally, including URLs or HTML.
                    st.text(", ".join(signal["matches"]))
                if result["score"] > sum(signal["points"] for signal in result["signals"]):
                    st.caption("A request combined with pressure adds 15 points.")
            else:
                st.write("No phrases in the simple rule list matched.")
            st.write("Verify unexpected requests independently. Keep OTPs, passwords, and PINs private.")

    st.divider()
    with st.expander("How this simple version works"):
        st.write("Python checks six small rule lists and adds their points. The total selects one of three labels.")
        st.write("0–34: Safe · 35–64: Suspicious · 65–100: Manipulative")
        st.caption("A sensitive request combined with pressure adds 15 points. The score is capped at 95.")
        st.write("This starter uses written rules. It has no trained AI model and no measured accuracy claim.")
        st.caption("English text only. Rules can miss scams or flag ordinary messages. Links are never opened. Your messages are not saved by this app.")


if __name__ == "__main__":
    main()
