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


def play_round(user_choice: str) -> None:
    computer_choice = random.choice(list(CHOICES.keys()))
    outcome = determine_winner(user_choice, computer_choice)

    if outcome == "user":
        st.session_state.scores["user"] += 1
        message = "You win this round!"
    elif outcome == "computer":
        st.session_state.scores["computer"] += 1
        message = "Computer wins this round!"
    else:
        st.session_state.scores["ties"] += 1
        message = "It's a tie!"

    st.session_state.last_round = {
        "user": user_choice,
        "computer": computer_choice,
        "outcome": outcome,
        "message": message,
    }
    st.session_state.history.insert(
        0,
        f"You: {CHOICES[user_choice]} {user_choice} vs "
        f"CPU: {CHOICES[computer_choice]} {computer_choice} -> {message}",
    )
    st.session_state.history = st.session_state.history[:10]


