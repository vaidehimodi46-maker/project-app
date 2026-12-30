import streamlit as st
import pandas as pd
import plotly.express as px
import statistics
import numpy as np


import streamlit as st

st.set_page_config(
    page_title="Lumi Calculator",
    page_icon="🧮",
    layout="centered"
)

# CSS DESIGN
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap');

.stApp {
    background: linear-gradient(135deg, #fce7f3, #ede9fe, #e0e7ff);
    font-family: 'Poppins', sans-serif;
}

.block-container {
    max-width: 520px;
    padding-top: 40px;
}

.heading {
    text-align: center;
    color: #51416f;
    font-size: 42px;
    font-weight: 700;
}

.subtitle {
    text-align: center;
    color: #9385a9;
    margin-bottom: 30px;
}

div.stButton > button {
    width: 100%;
    height: 85px;
    min-height: 85px;
    border-radius: 20px;
    border: none;
    background: #ffffffd9;
    color: #55446e;
    font-size: 28px;
    font-weight: 700;
    box-shadow: 0 6px 15px #8b78aa30;
    transition: all 0.2s ease;
}

div.stButton > button:hover {
    background: #dfd0f5;
    color: #45365f;
    transform: scale(1.04);
}
}

div.stButton > button {
    width: 100%;
    height: 65px;
    border-radius: 16px;
    border: none;
    background: #ffffffc9;
    color: #55446e;
    font-size: 22px;
    font-weight: 600;
    box-shadow: 0 5px 12px #8b78aa22;
}

div.stButton > button:hover {
    background: #e9dff8;
    color: #45365f;
    border: 1px solid #c9b5e8;
}

div[data-testid="stHorizontalBlock"] {
    gap: 14px;
    margin-bottom: 12px;
}
}

.result {
    background: #ffffffb8;
    padding: 15px;
    border-radius: 15px;
    text-align: center;
    color: #594773;
    font-size: 20px;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# HEADING
st.markdown('<div class="heading">Lumi ✨</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Your smart little calculator</div>', unsafe_allow_html=True)

# SESSION STATE
if "expression" not in st.session_state:
    st.session_state.expression = ""

if "result" not in st.session_state:
    st.session_state.result = "0"

def calculate(value):

    if value == "AC":
        st.session_state.expression = ""
        st.session_state.result = "0"

    elif value == "DEL":
        st.session_state.expression = st.session_state.expression[:-1]
        st.session_state.result = st.session_state.expression or "0"

    elif value == "=":
        try:
            expression = st.session_state.expression

            allowed = set("0123456789+-*/.() ")

            if not expression or any(c not in allowed for c in expression):
                raise ValueError

            answer = eval(expression, {"__builtins__": {}}, {})

            st.session_state.result = str(answer)
            st.session_state.expression = str(answer)

        except ZeroDivisionError:
            st.session_state.result = "Cannot divide by zero"

        except Exception:
            st.session_state.result = "Invalid Expression"

    else:
        if st.session_state.result in [
            "Cannot divide by zero", "Invalid Expression"
        ]:
            st.session_state.expression = ""

        st.session_state.expression += value
        st.session_state.result = st.session_state.expression

# DISPLAY
st.markdown(
    f'<div class="display">{st.session_state.expression or "0"}</div>',
    unsafe_allow_html=True
)

# BUTTONS
buttons = [
    ["AC", "DEL", "(", ")"],
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for i, row in enumerate(buttons):
    columns = st.columns(4)

    for j, button in enumerate(row):
        with columns[j]:
            if st.button(button, key=f"btn_{i}_{j}"):
                calculate(button)
                st.rerun()

st.markdown(
    '<p style="text-align:center;color:#9687aa;margin-top:25px;">'
    'Made with love ♡</p>',
    unsafe_allow_html=True
)

