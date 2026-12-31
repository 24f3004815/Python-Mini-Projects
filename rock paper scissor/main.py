import random
import streamlit as st

st.set_page_config(page_title="Rock, Paper, Scissors", page_icon="✊")

CHOICES = {
    "Rock": "✊",
    "Paper": "✋",
    "Scissors": "✌️",
}
BEATS = {
    "Rock": "Scissors",
    "Paper": "Rock",
    "Scissors": "Paper",
}

