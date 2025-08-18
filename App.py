import random
import time
import streamlit as st

st.set_page_config(page_title="TimesTable RockStars", page_icon="🎸")

st.title("TimesTable RockStars")
st.subheader("Train your brain with fast Mental Math")

# Time limits for each difficulty
time_limits = {"Easy": 20, "Medium": 10, "Hard": 5}

# Difficulty selection
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "Medium"

st.session_state.difficulty = st.selectbox(
    "Pick difficulty:",
    ["Easy", "Medium", "Hard"],
    index=["Easy", "Medium", "Hard"].index(st.session_state.difficulty)
)

# Game state initialization
for key, val in {
    "score": 0,
    "question_number": 0,
    "correct_answer": None,
    "start_time": None,
    "user_input": "",
    "num1": 0,
    "num2": 0,
    "op": ""
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

def generate_question():
    """Generate a new math question based on difficulty."""
    if st.session_state.difficulty == "Easy":
        num_range = (1, 10)
    elif st.session_state.difficulty == "Medium":
        num_range = (5, 20)
    else:
        num_range = (10, 50)

    num1 = random.randint(*num_range)
    num2 = random.randint(*num_range)
    op = random.choice(['+', '-', '*', '/'])

    if op == '/':
        num1 = num1 * num2  # ensures integer result
        answer = num1 // num2
    elif op == '+':
        answer = num1 + num2
    elif op == '-':
        answer = num1 - num2
    else:  # '*'
        answer = num1 * num2

    st.session_state.num1 = num1
    st.session_state.num2 = num2
    st.session_state.op = op
    st.session_state.correct_answer = answer
    st.session_state.start_time = time.time()
    st.session_state.question_number += 1
    st.session_state.user_input = ""

    # Create first question if needed
if st.session_state.correct_answer is None:
    generate_question()

# Timer handling
elapsed = int(time.time() - st.session_state.start_time)
remaining = time_limits[st.session_state.difficulty] - elapsed

if remaining <= 0:
    st.error("⏳ Time's up!")
    generate_question()
    st.experimental_rerun()

# Progress bar & timer text
st.progress(max(0.0, remaining / time_limits[st.session_state.difficulty]))
st.write(f"Time left: {max(0, remaining)} seconds")

# Show question
st.markdown(
    f"### Q{st.session_state.question_number}: "
    f"{st.session_state.num1} {st.session_state.op} {st.session_state.num2}"
)

# Answer input
answer = st.text_input("Your answer:", value=st.session_state.user_input)
st.session_state.user_input = answer

# Exit option
if answer.strip().lower() == "exit":
    st.success(f"Final score: {st.session_state.score}")
    st.stop()

# Process valid numeric answers
try:
    if answer.strip() != "":
        if float(answer) == st.session_state.correct_answer:
            st.success("✅ Correct!")
            st.session_state.score += 1
        else:
            st.error(f"❌ Incorrect! Answer: {st.session_state.correct_answer}")
        generate_question()
        st.experimental_rerun()
except ValueError:
    pass  # Non-numeric input ignored

# Show score
st.write(f"Score: {st.session_state.score}")#

# --- Replace your current Timer section with this ---

# Timer container
timer_placeholder = st.empty()

# Show a live countdown without breaking game logic
while True:
    elapsed = int(time.time() - st.session_state.start_time)
    remaining = time_limits[st.session_state.difficulty] - elapsed

    if remaining <= 0:
        timer_placeholder.error("⏳ Time's up!")
        generate_question()
        st.rerun()

    # Update progress and timer text live
    timer_placeholder.progress(max(0.0, remaining / time_limits[st.session_state.difficulty]))
    timer_placeholder.write(f"Time left: {remaining} seconds")

    time.sleep(1)
    # Break the loop so rest of the game code runs
    break