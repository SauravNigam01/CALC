import streamlit as st

# ── Title ───────────────────────────────────────────────
st.title("Simple Calculator")

# ── Input Numbers ───────────────────────────────────────
num1 = st.number_input("Enter first number", value=0)
num2 = st.number_input("Enter second number", value=0)

# ── Choose Operation ────────────────────────────────────
operation = st.selectbox("Choose an operation", ["Add", "Subtract", "Multiply", "Divide"])

# ── Calculate Result ────────────────────────────────────
result = None
if operation == "Add":
    result = num1 + num2
elif operation == "Subtract":
    result = num1 - num2
elif operation == "Multiply":
    result = num1 * num2
elif operation == "Divide":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "Error: Cannot divide by zero"

# ── Show Result ────────────────────────────────────────
st.write("Result:", result)
