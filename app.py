import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from gtts import gTTS

from utils.preprocess import load_data, calculate_average
from model.recommendation_model import recommend

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(page_title="Adaptive Learning", layout="centered")

st.title("🎓 Adaptive Learning Recommendation System")

# =========================
# SUBJECT STATUS FUNCTION
# =========================
def get_status(mark):
    if mark < 40:
        return "Weak"
    elif mark < 70:
        return "Average"
    else:
        return "Strong"

# =========================
# FEEDBACK FUNCTION
# =========================
def get_feedback(mark):
    if mark < 40:
        return "Focus on basic concepts and practice daily."
    elif mark < 70:
        return "Good performance, but needs more revision."
    else:
        return "Excellent work! Keep practicing advanced questions."

# =========================
# SPEAK FUNCTION
# =========================
def speak(text):

    tts = gTTS(text=text, lang='en')

    tts.save("feedback.mp3")

    audio_file = open("feedback.mp3", "rb")

    st.audio(audio_file.read(), format="audio/mp3")

# =========================
# LOAD DATA
# =========================
data = load_data()
data = calculate_average(data)

# =========================
# SHOW DATASET
# =========================
st.subheader("📊 Student Dataset")
st.dataframe(data)

# =========================
# STUDENT SELECTION
# =========================
student = st.selectbox("👤 Select Student", data["Name"])

if student:

    student_data = data[data["Name"] == student]

    avg = float(student_data["Average"])

    # =========================
    # PERFORMANCE DETAILS
    # =========================
    st.subheader("📈 Performance Details")
    st.write(student_data)

    # =========================
    # RECOMMENDATION
    # =========================
    st.subheader("🎯 Recommendation")

    recommendation = recommend(avg)

    st.success(recommendation)

    # =========================
    # SUBJECT ANALYSIS
    # =========================
    st.subheader("📊 Subject-wise Analysis")

    math = float(student_data["Math"])
    science = float(student_data["Science"])
    english = float(student_data["English"])

    # Math
    math_feedback = get_feedback(math)

    st.write(f"Math: {math} → {get_status(math)}")
    st.info(math_feedback)

    # Science
    science_feedback = get_feedback(science)

    st.write(f"Science: {science} → {get_status(science)}")
    st.info(science_feedback)

    # English
    english_feedback = get_feedback(english)

    st.write(f"English: {english} → {get_status(english)}")
    st.info(english_feedback)

    # =========================
    # 🔊 SPEAK BUTTON
    # =========================
    if st.button("🔊 Speak Feedback"):

        full_feedback = f"""
        Student name is {student}.

        Recommendation: {recommendation}.

        Math marks are {math}.
        Math performance is {get_status(math)}.
        {math_feedback}

        Science marks are {science}.
        Science performance is {get_status(science)}.
        {science_feedback}

        English marks are {english}.
        English performance is {get_status(english)}.
        {english_feedback}
        """

        speak(full_feedback)

    # =========================
    # 1. 3D GRAPH
    # =========================
    st.subheader("📊 3D Performance Graph")

    fig = plt.figure()

    ax = fig.add_subplot(111, projection='3d')

    x = data["Math"]
    y = data["Science"]
    z = data["English"]

    ax.scatter(x, y, z)

    # Highlight selected student
    ax.scatter(
        student_data["Math"],
        student_data["Science"],
        student_data["English"]
    )

    ax.set_xlabel("Math")
    ax.set_ylabel("Science")
    ax.set_zlabel("English")

    plt.title("3D Student Performance")

    st.pyplot(fig)

    # =========================
    # 2. BAR GRAPH
    # =========================
    st.subheader("📊 Average Performance Comparison")

    fig2 = plt.figure()

    plt.bar(data["Name"], data["Average"])

    plt.xticks(rotation=45)

    plt.xlabel("Students")
    plt.ylabel("Average Marks")

    plt.title("Average Marks of Students")

    st.pyplot(fig2)

    # =========================
    # 3. PIE CHART
    # =========================
    st.subheader("📊 Subject Distribution")

    labels = ["Math", "Science", "English"]

    values = [
        math,
        science,
        english
    ]

    fig3 = plt.figure()

    plt.pie(values, labels=labels, autopct="%1.1f%%")

    plt.title("Subject Contribution")

    st.pyplot(fig3)

    # =========================
    # 4. LINE GRAPH
    # =========================
    st.subheader("📈 Subject-wise Performance Trend")

    fig4 = plt.figure()

    plt.plot(data["Name"], data["Math"], label="Math")
    plt.plot(data["Name"], data["Science"], label="Science")
    plt.plot(data["Name"], data["English"], label="English")

    plt.xticks(rotation=45)

    plt.legend()

    plt.title("Performance Trend")

    st.pyplot(fig4)

    # =========================
    # 5. HEATMAP
    # =========================
    st.subheader("🔥 Performance Heatmap")

    heatmap_data = data[["Math", "Science", "English"]]

    fig5 = plt.figure()

    plt.imshow(heatmap_data, aspect='auto')

    plt.colorbar()

    plt.xticks([0, 1, 2], ["Math", "Science", "English"])

    plt.yticks(range(len(data)), data["Name"])

    plt.title("Student Performance Heatmap")

    st.pyplot(fig5)
