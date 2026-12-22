import streamlit as st

# Page setup (must be the first Streamlit command)
st.set_page_config(page_title="Smart Student Planner", page_icon="📚")

st.title("📚 Smart Student Planner")
st.write("Move the sliders to see how much study time you have before your exams.")

# ----- Inputs -----
subjects = st.slider("Number of subjects", min_value=1, max_value=12, value=5)
daily_hours = st.slider("Daily study hours", min_value=0.5, max_value=16.0, value=4.0, step=0.5)
days = st.slider("Days until exams", min_value=1, max_value=180, value=30)

# ----- Calculations -----
total_hours = daily_hours * days
hours_per_subject = total_hours / subjects

# ----- Results -----
st.subheader("Your study plan")

col1, col2 = st.columns(2)
col1.metric("Total study hours", f"{total_hours:.1f}")
col2.metric("Hours per subject", f"{hours_per_subject:.1f}")

st.info(
    f"Study {daily_hours:.1f} hours a day for {days} days, "
    f"giving each of your {subjects} subjects about {hours_per_subject:.1f} hours."
)

if daily_hours > 10:
    st.warning("That is a very heavy daily load. Remember to plan sleep and breaks.")