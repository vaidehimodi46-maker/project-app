import streamlit as st
import pandas as pd
import plotly.express as px
import statistics
import numpy as np


import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Lumi Calculator",
    page_icon="💜",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: #f5f1fc;
}
header, footer, #MainMenu {
    visibility: hidden;
}
.block-container {
    max-width: 500px;
    padding: 25px 10px;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="text-align:center;color:#70549b;
font-size:34px;letter-spacing:3px;">
LUMI ✨
</h1>
<p style="text-align:center;color:#9b8bb5;
font-size:13px;letter-spacing:2px;">
YOUR BEAUTIFUL CALCULATOR
</p>
""", unsafe_allow_html=True)

calculator = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 10px;
    background: #f5f1fc;
    font-family: Arial, sans-serif;
}

.calculator {
    width: 100%;
    max-width: 390px;
    margin: 12px auto;
    padding: 20px;
    background: #ffffff;
    border-radius: 28px;
    box-shadow: 0 12px 35px #b6a4d533;
}

.display {
    min-height: 130px;
    padding: 20px;
    margin-bottom: 22px;
    background: #f1ebfa;
    border-radius: 20px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    align-items: flex-end;
    overflow: hidden;
}

.expression {
    color: #9b8bb5;
    font-size: 17px;
    min-height: 25px;
    overflow-wrap: anywhere;
}

.result {
    color: #574275;
    font-size: clamp(30px, 9vw, 43px);
    font-weight: bold;
    margin-top: 8px;
    overflow-wrap: anywhere;
}

.keys {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 11px;
}

button {
    width: 100%;
    aspect-ratio: 1 / 0.88;
    border: none;
    border-radius: 17px;
    background: #f4f0fa;
    color: #654e87;
    font-size: clamp(19px, 5vw, 24px);
    font-weight: 600;
    cursor: pointer;
    transition: 0.15s;
    -webkit-tap-highlight-color: transparent;
}

button:active {
    transform: scale(0.94);
}

.operator {
    background: #e5daf7;
    color: #7856a6;
}

.action {
    background: #fceaf3;
    color: #bd7199;
}

.equal {
    background: linear-gradient(135deg, #a98bd4, #8265b6);
    color: white;
}

.zero {
    grid-column: span 2;
    aspect-ratio: auto;
}

@media (max-width: 360px) {
    .calculator {
        padding: 13px;
    }

    .keys {
        gap: 8px;
    }

    button {
        border-radius: 13px;
    }
}
</style>
</head>

<body>
<div class="calculator">

    <div class="display">
        <div class="expression" id="expression">Ready</div>
        <div class="result" id="result">0</div>
    </div>

    <div class="keys">
        <button class="action" onclick="clearAll()">AC</button>
        <button class="action" onclick="removeLast()">DEL</button>
        <button class="operator" onclick="press('%')">%</button>
        <button class="operator" onclick="press('/')">÷</button>

        <button onclick="press('7')">7</button>
        <button onclick="press('8')">8</button>
        <button onclick="press('9')">9</button>
        <button class="operator" onclick="press('*')">×</button>

        <button onclick="press('4')">4</button>
        <button onclick="press('5')">5</button>
        <button onclick="press('6')">6</button>
        <button class="operator" onclick="press('-')">−</button>

        <button onclick="press('1')">1</button>
        <button onclick="press('2')">2</button>
        <button onclick="press('3')">3</button>
        <button class="operator" onclick="press('+')">+</button>

        <button class="zero" onclick="press('0')">0</button>
        <button onclick="press('.')">.</button>
        <button class="equal" onclick="calculate()">=</button>
    </div>
</div>

<script>
let expression = "";
let justCalculated = false;

const display = document.getElementById("result");
const expDisplay = document.getElementById("expression");

function update() {
    expDisplay.textContent = expression || "Ready";
    display.textContent = expression || "0";
}

function press(value) {
    if (justCalculated && /[0-9.]/.test(value)) {
        expression = "";
    }

    justCalculated = false;

    if (value === ".") {
        let last = expression.split(/[+\\-*/%]/).pop();
        if (last.includes(".")) return;
    }

    expression += value;
    update();
}

function clearAll() {
    expression = "";
    justCalculated = false;
    update();
}

function removeLast() {
    expression = expression.slice(0, -1);
    justCalculated = false;
    update();
}

function calculate() {
    try {
        if (!expression) return;

        if (!/^[0-9+*/%.\\-\\s]+$/.test(expression)) {
            throw new Error("Invalid");
        }

        let converted = expression.replace(
            /(\\d+(?:\\.\\d+)?)%/g, "($1/100)"
        );

        let answer = Function(
            '"use strict"; return (' + converted + ')'
        )();

        if (!Number.isFinite(answer)) {
            throw new Error("Invalid");
        }

        expDisplay.textContent = expression + " =";
        expression = String(Number(answer.toPrecision(12)));
        display.textContent = expression;
        justCalculated = true;

    } catch (error) {
        display.textContent = "Error";
        expression = "";
        justCalculated = false;
    }
}

update();
</script>
</body>
</html>
"""

components.html(calculator, height=570, scrolling=False)
