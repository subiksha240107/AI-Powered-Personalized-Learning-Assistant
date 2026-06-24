import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="EduAI - Personalized Learning Analytics System",
    page_icon="🎓",
    layout="wide"
)

# -----------------------------
# Header
# -----------------------------
st.title("🎓 EduAI - Personalized Learning Analytics System")

st.markdown("""
### 🚀 Smart Learning Dashboard

This AI-powered system analyzes student performance and generates
personalized learning recommendations to improve learning outcomes.
""")

st.divider()

# -----------------------------
# Student Details
# -----------------------------
st.subheader("📝 Student Details")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("Student Name")

with col2:
    subject = st.selectbox(
        "Select Subject",
        [
            "Python",
            "Java",
            "Machine Learning",
            "Data Science",
            "NLP",
            "HTML",
            "CSS",
            "JavaScript",
            "C",
            "C++",
            "SQL"
        ]
    )

st.divider()

# -----------------------------
# Academic Performance
# -----------------------------
st.subheader("📊 Academic Performance")

quiz = st.slider(
    "Quiz Score",
    min_value=0,
    max_value=100,
    value=50
)

assignment = st.slider(
    "Assignment Score",
    min_value=0,
    max_value=100,
    value=50
)

attendance = st.slider(
    "Attendance Percentage",
    min_value=0,
    max_value=100,
    value=75
)

# -----------------------------
# Analyze Button
# -----------------------------
if st.button("🔍 Analyze Student"):

    if name.strip() == "":
        st.error("Please enter Student Name")
        st.stop()

    # Overall Score
    overall = (
        quiz * 0.4 +
        assignment * 0.3 +
        attendance * 0.3
    )

    # Performance Level
    if overall < 40:
        level = "🔴 Beginner"

        recommendation = """
• Revise basic concepts

• Watch tutorial videos

• Practice beginner exercises

• Focus on understanding fundamentals
"""

        study_plan = """
📚 Daily Study Plan

• 3 Hours Learning

• 1 Hour Practice

• 30 Minutes Revision
"""

    elif overall <= 70:
        level = "🟡 Intermediate"

        recommendation = """
• Solve coding exercises

• Take weekly quizzes

• Improve weak topics

• Practice real-world examples
"""

        study_plan = """
📚 Daily Study Plan

• 2 Hours Learning

• 1 Hour Coding Practice

• Weekly Mock Test
"""

    else:
        level = "🟢 Advanced"

        recommendation = """
• Build mini projects

• Solve advanced problems

• Participate in coding challenges

• Explore industry-level applications
"""

        study_plan = """
📚 Daily Study Plan

• 1 Hour Learning

• Project Development

• Competitive Programming
"""

    st.success("✅ Analysis Completed Successfully")

    st.divider()

    # -----------------------------
    # Dashboard Metrics
    # -----------------------------
    st.subheader("📈 Performance Dashboard")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Quiz Score", quiz)
    c2.metric("Assignment", assignment)
    c3.metric("Attendance", attendance)
    c4.metric("Overall Score", round(overall, 2))

    st.divider()

    # -----------------------------
    # Student Report
    # -----------------------------
    st.subheader("📋 Student Report")

    left, right = st.columns(2)

    with left:
        st.write("### 👤 Student Information")
        st.write(f"**Name:** {name}")
        st.write(f"**Subject:** {subject}")

    with right:
        st.write("### 🎯 Performance Analysis")
        st.write(f"**Performance Level:** {level}")
        st.write(f"**Overall Score:** {overall:.2f}")

    st.write("### 📈 Overall Progress")
    st.progress(int(overall))

    st.divider()

    # -----------------------------
    # Recommendation
    # -----------------------------
    st.subheader("💡 Personalized Recommendation")
    st.info(recommendation)

    st.subheader("📚 Suggested Study Plan")
    st.success(study_plan)

    st.divider()

    # -----------------------------
    # Resources
    # -----------------------------
    st.subheader("🔗 Recommended Learning Resources")

    resources = {
        "Python": "Practice Python basics, functions, OOP, file handling and projects.",
        "Java": "Focus on OOP, collections and exception handling.",
        "Machine Learning": "Learn regression, classification and model evaluation.",
        "Data Science": "Practice Pandas, NumPy and visualization.",
        "NLP": "Study tokenization, embeddings and transformers.",
        "HTML": "Build responsive web pages.",
        "CSS": "Practice Flexbox and Grid layouts.",
        "JavaScript": "Work with DOM manipulation and APIs.",
        "C": "Focus on pointers and memory management.",
        "C++": "Practice OOP and STL concepts.",
        "SQL": "Learn joins, subqueries and database design."
    }

    st.write(resources.get(subject, "No resources available."))

    st.divider()

    # -----------------------------
    # Performance Chart
    # -----------------------------
    st.subheader("📊 Performance Analysis Chart")

    data = pd.DataFrame({
        "Category": ["Quiz", "Assignment", "Attendance"],
        "Score": [quiz, assignment, attendance]
    })

    fig, ax = plt.subplots(figsize=(7, 4))

    ax.bar(
        data["Category"],
        data["Score"]
    )

    ax.set_ylim(0, 100)
    ax.set_ylabel("Score")
    ax.set_title("Student Performance Analysis")

    st.pyplot(fig)

    st.divider()

    # -----------------------------
    # Final Assessment
    # -----------------------------
    st.subheader("🏆 Final Assessment")

    if overall >= 80:
        st.balloons()
        st.success(
            "🌟 Excellent Performance! Keep up the outstanding work."
        )

    elif overall >= 60:
        st.info(
            "👍 Good Progress! Continue practicing regularly."
        )

    else:
        st.warning(
            "📖 Additional effort is required to improve performance."
        )

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Developed as part of AI-Powered Personalized Learning Assistant Project"
)