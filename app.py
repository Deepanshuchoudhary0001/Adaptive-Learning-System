import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

from utils.preprocess import load_data, calculate_average
from model.recommendation_model import recommend

# Page config
st.set_page_config(page_title="Adaptive Learning", layout="centered")

st.title("🎓 Adaptive Learning Recommendation System")

# 🔥 Function: Subject Status
def get_status(mark):
    if mark < 40:
        return "🔴 Weak"
    elif mark < 70:
        return "🟠 Average"
    else:
        return "🟢 Strong"

# Load data
data = load_data()
data = calculate_average(data)

# Show dataset
st.subheader("📊 Student Dataset")
st.dataframe(data)

# Select student
student = st.selectbox("👤 Select Student", data["Name"])

if student:
    student_data = data[data["Name"] == student]
    avg = float(student_data["Average"])

    # 📈 Performance
    st.subheader("📈 Performance Details")
    st.write(student_data)

    # 🎯 Recommendation
    st.subheader("🎯 Recommendation")
    st.success(recommend(avg))

    # =========================
    # 🔥 Subject-wise Analysis (NEW FEATURE)
    # =========================
    st.subheader("📊 Subject-wise Analysis")

    math = float(student_data["Math"])
    science = float(student_data["Science"])
    english = float(student_data["English"])

    st.write(f"Math: {math} → {get_status(math)}")
    st.write(f"Science: {science} → {get_status(science)}")
    st.write(f"English: {english} → {get_status(english)}")

    # =========================
    # 🔥 1. 3D GRAPH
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

    ax.set_xlabel("Math Marks")
    ax.set_ylabel("Science Marks")
    ax.set_zlabel("English Marks")

    plt.title("3D Student Performance")

    st.pyplot(fig)

    # =========================
    # 🔥 2. BAR GRAPH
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
    # 🔥 3. PIE CHART
    # =========================
    st.subheader("📊 Subject Distribution (Selected Student)")

    labels = ["Math", "Science", "English"]
    values = [
        float(student_data["Math"]),
        float(student_data["Science"]),
        float(student_data["English"])
    ]

    fig3 = plt.figure()
    plt.pie(values, labels=labels, autopct="%1.1f%%")

    plt.title("Subject Contribution")

    st.pyplot(fig3)

    # =========================
    # 🔥 4. LINE GRAPH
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
    # 🔥 5. HEATMAP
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

    