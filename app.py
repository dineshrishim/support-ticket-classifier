import streamlit as st

def classify_issue(text):
    text = text.lower()

    categories = {
        "Billing": ["refund", "charged", "charge", "billed", "payment", "money", "transaction", "overcharged"],
        "Account": ["login", "password", "sign in", "account", "locked", "verify", "authentication"],
        "Technical": ["crash", "bug", "error", "freeze", "slow", "not working", "broken", "glitch"],
        "Shipping": ["order", "delivery", "shipped", "arrived", "tracking", "package", "lost", "delayed"]
    }
    scores = { "Billing": 0, "Account": 0, "Technical": 0, "Shipping": 0 }
    for category, keywords in categories.items():
        for word in keywords:
            if word in text:
                scores[category] += 1
    return max(scores, key=scores.get)
def suggest_solution(category):
    solutions = {
        "Billing": "Check payment history and request refund.",
        "Account": "Reset password or recover account.",
        "Technical": "Restart app or clear cache.",
        "Shipping": "Track your order or contact support."
    }
    return solutions.get(category, "Contact support.")

st.title("Customer Support System")
st.write("Enter a support issue and get an instant suggested solution.")

user_input = st.text_input("Describe the issue:")

if user_input:
    category = classify_issue(user_input)
    solution = suggest_solution(category)

    st.subheader("Issue:")
    st.write(category)

    st.subheader("Solution")
    st.write(solution)