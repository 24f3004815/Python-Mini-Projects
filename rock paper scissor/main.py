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

# Initialize session state so scores persist across reruns
if "scores" not in st.session_state:
    st.session_state.scores = {"user": 0, "computer": 0, "ties": 0}
if "history" not in st.session_state:
    st.session_state.history = []
if "last_round" not in st.session_state:
    st.session_state.last_round = None


def determine_winner(user_choice: str, computer_choice: str) -> str:
    if user_choice == computer_choice:
        return "tie"
    if BEATS[user_choice] == computer_choice:
        return "user"
    return "computer"


