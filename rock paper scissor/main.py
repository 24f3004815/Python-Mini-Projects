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


st.title("Rock, Paper, Scissors")
st.caption("Pick a move to play against the computer and track your session score.")

# Scoreboard
c1, c2, c3 = st.columns(3)
c1.metric("You", st.session_state.scores["user"])
c2.metric("Ties", st.session_state.scores["ties"])
c3.metric("Computer", st.session_state.scores["computer"])

st.divider()

# Move buttons
st.subheader("Choose your move")
btn_cols = st.columns(3)
for col, (move, emoji) in zip(btn_cols, CHOICES.items()):
    with col:
        if st.button(f"{emoji} {move}", use_container_width=True, key=f"btn_{move}"):
            play_round(move)

# Latest round result
last = st.session_state.last_round
if last:
    st.divider()
    r1, r2 = st.columns(2)
    r1.markdown(f"**Your choice:** {CHOICES[last['user']]} {last['user']}")
    r2.markdown(f"**Computer choice:** {CHOICES[last['computer']]} {last['computer']}")

    if last["outcome"] == "user":
        st.success(last["message"])
    elif last["outcome"] == "computer":
        st.error(last["message"])
    else:
        st.info(last["message"])

# Controls & recent history
with st.sidebar:
    st.header("Controls")
    if st.button("Reset Scoreboard", use_container_width=True):
        st.session_state.scores = {"user": 0, "computer": 0, "ties": 0}
        st.session_state.history = []
        st.session_state.last_round = None
        st.rerun()

    st.subheader("Recent Rounds")
    if st.session_state.history:
        for entry in st.session_state.history:
            st.write(f"- {entry}")
    else:
        st.caption("No rounds played yet.")


