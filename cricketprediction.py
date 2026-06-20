import streamlit as st
import random
import matplotlib.pyplot as plt

def win_probability(target, current_score, wickets_lost, overs_left):
    runs_needed = target - current_score
    
    if runs_needed <= 0:
        return 1.0
    
    required_run_rate = runs_needed / overs_left
    
    prob = 1 - (required_run_rate / 12)
    prob = prob - (wickets_lost * 0.05)
    
    prob = max(0, min(prob, 1))
    
    return prob


# 🌈 IPL THEME STYLE
st.set_page_config(page_title="IPL Live Dashboard", layout="wide")

st.markdown("""
    <style>
    .main {
        background-color: #0b1f3a;
        color: white;
    }
    .stButton>button {
        background-color: #ffcc00;
        color: black;
        font-weight: bold;
        border-radius: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# 🏏 HEADER
st.title("🏏 IPL LIVE MATCH DASHBOARD")
st.markdown("### Real-Time Match Prediction System")

# 🔹 INPUT SECTION
col1, col2 = st.columns(2)

with col1:
    team_name = st.text_input("🏏 Batting Team")
    target = st.number_input("🎯 Target Score", min_value=1, step=1)
    current_score = st.number_input("📊 Current Score", min_value=0, step=1)

with col2:
    wickets_lost = st.number_input("❌ Wickets Lost", min_value=0, max_value=10, step=1)
    overs_left = st.number_input("⏳ Overs Left", min_value=0.1, step=0.1)

overs_completed = 20 - overs_left

# 🚀 BUTTON
if st.button("🚀 Predict Match Outcome"):

    probability = win_probability(target, current_score, wickets_lost, overs_left)

    runs_needed = target - current_score

    required_run_rate = runs_needed / overs_left if overs_left > 0 else 0
    current_run_rate = current_score / overs_completed if overs_completed > 0 else 0

    predicted_score = current_score + (current_run_rate * overs_left)

    # 🟡 SCORECARD STYLE
    st.markdown("---")
    st.subheader(f"🏟️ {team_name} Scorecard")

    col3, col4, col5 = st.columns(3)

    col3.metric("Score", f"{current_score}/{wickets_lost}")
    col4.metric("Overs Left", overs_left)
    col5.metric("Target", target)

    st.markdown("---")

    # 📊 METRICS ROW
    col6, col7, col8 = st.columns(3)

    col6.metric("📈 Required RR", round(required_run_rate, 2))
    col7.metric("📊 Current RR", round(current_run_rate, 2))
    col8.metric("🏁 Predicted Score", round(predicted_score))

    st.markdown("---")

    # 🎯 WIN PROBABILITY DISPLAY
    st.subheader(f"🔥 Winning Probability: {round(probability * 100, 2)} %")

    # ✅ FIXED RESULT LOGIC
    if predicted_score >= target:
        st.success(f"🏆 {team_name} is likely to WIN!")
    else:
        if random.random() < probability:
            st.success(f"🏆 {team_name} is likely to WIN!")
        else:
            st.error(f"💔 {team_name} is likely to LOSE!")

    # 📈 GRAPH
    overs = []
    probabilities = []

    temp_score = current_score
    temp_overs_left = overs_left

    for i in range(int(overs_left)):
        prob = win_probability(target, temp_score, wickets_lost, temp_overs_left)
        
        overs.append(i + 1)
        probabilities.append(prob * 100)
        
        temp_score += 6
        temp_overs_left -= 1
        
        if temp_overs_left <= 0:
            break

    fig, ax = plt.subplots()
    ax.plot(overs, probabilities, marker='o')

    ax.set_xlabel("Overs Progression")
    ax.set_ylabel("Winning Probability (%)")
    ax.set_title(f"{team_name} Win Probability Curve")
    ax.grid()

    st.pyplot(fig)