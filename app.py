import streamlit as st

from src.chatbot import get_response

from src.quiz import (
    generate_quiz,
    calculate_score,
    get_performance_level
)


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Personalized E-Learning Chatbot",
    page_icon="🎓",
    layout="wide"
)


# ==================================================
# TITLE
# ==================================================

st.title("🎓 Personalized E-Learning Chatbot")

st.write(
    "AI-powered personalized learning system using "
    "NLP, BiLSTM Deep Learning, Quiz Analysis and "
    "Recommendation."
)

st.markdown("---")


# ==================================================
# SIDEBAR - STUDENT PROFILE
# ==================================================

st.sidebar.title("👨‍🎓 Student Profile")

student_name = st.sidebar.text_input(
    "Enter your name"
)

course = st.sidebar.selectbox(
    "Select your course",
    [
        "Python",
        "SQL",
        "Machine Learning",
        "Deep Learning",
        "Natural Language Processing",
        "Data Science",
        "Statistics"
    ]
)

st.sidebar.markdown("---")


# ==================================================
# SESSION STATE
# ==================================================

if "messages" not in st.session_state:
    st.session_state.messages = []


if "quiz" not in st.session_state:
    st.session_state.quiz = None


if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = None


if "quiz_total" not in st.session_state:
    st.session_state.quiz_total = None


if "quiz_percentage" not in st.session_state:
    st.session_state.quiz_percentage = None


if "quiz_topic" not in st.session_state:
    st.session_state.quiz_topic = None


# ==================================================
# WELCOME
# ==================================================

if student_name:

    st.success(
        f"Welcome, {student_name}! 👋"
    )

else:

    st.info(
        "Please enter your name in the sidebar."
    )


# ==================================================
# TABS
# ==================================================

chat_tab, quiz_tab, performance_tab = st.tabs(
    [
        "💬 AI Chatbot",
        "📝 Quiz",
        "📊 Performance"
    ]
)


# ==================================================
# TAB 1 - AI CHATBOT
# ==================================================

with chat_tab:

    st.header(
        "💬 Ask Your Learning Assistant"
    )

    st.write(
        f"Selected Course: **{course}**"
    )

    st.markdown("---")


    # ----------------------------------------------
    # Display Previous Messages
    # ----------------------------------------------

    for message in st.session_state.messages:

        with st.chat_message(
            message["role"]
        ):

            st.write(
                message["content"]
            )

            if (
                message["role"] == "assistant"
                and "intent" in message
            ):

                st.caption(
                    f"Intent: {message['intent']} | "
                    f"Confidence: "
                    f"{message['confidence']:.2%}"
                )


    # ----------------------------------------------
    # Chat Input
    # ----------------------------------------------

    # ==================================================
# CHAT INPUT - MAIN PAGE LEVEL
# ==================================================

user_input = st.chat_input(
    "Ask your learning question..."
)

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    response, intent, confidence = get_response(
        user_input
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "intent": intent,
        "confidence": confidence
    })

    st.rerun()


    if user_input:

        # ------------------------------------------
        # User Message
        # ------------------------------------------

        with st.chat_message("user"):

            st.write(user_input)


        st.session_state.messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )


        # ------------------------------------------
        # Model Prediction
        # ------------------------------------------

        response, intent, confidence = get_response(
            user_input
        )


        # ------------------------------------------
        # Bot Response
        # ------------------------------------------

        with st.chat_message("assistant"):

            st.write(response)

            st.caption(
                f"Intent: {intent} | "
                f"Confidence: {confidence:.2%}"
            )


        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
                "intent": intent,
                "confidence": confidence
            }
        )


# ==================================================
# TAB 2 - QUIZ
# ==================================================

with quiz_tab:

    st.header(
        "📝 Personalized Learning Quiz"
    )

    st.write(
        "Test your knowledge and identify areas "
        "where you need improvement."
    )

    st.markdown("---")


    # ----------------------------------------------
    # Quiz Settings
    # ----------------------------------------------

    col1, col2, col3 = st.columns(3)


    with col1:

        quiz_topic = st.selectbox(
            "Select Topic",
            [
                "All",
                "Python",
                "SQL",
                "Machine Learning",
                "Deep Learning",
                "NLP"
            ],
            key="quiz_topic_select"
        )


    with col2:

        quiz_difficulty = st.selectbox(
            "Difficulty",
            [
                "All",
                "Basic",
                "Intermediate",
                "Advanced"
            ],
            key="quiz_difficulty_select"
        )


    with col3:

        number_of_questions = st.selectbox(
            "Number of Questions",
            [5, 10],
            key="number_of_questions"
        )


    # ----------------------------------------------
    # Generate Quiz
    # ----------------------------------------------

    if st.button(
        "🚀 Generate Quiz",
        type="primary"
    ):

        quiz = generate_quiz(
            topic=quiz_topic,
            difficulty=quiz_difficulty,
            number_of_questions=number_of_questions
        )


        if quiz is None or len(quiz) == 0:

            st.error(
                "No questions available for the "
                "selected topic and difficulty."
            )

        else:

            st.session_state.quiz = quiz

            st.session_state.quiz_topic = quiz_topic

            st.session_state.quiz_submitted = False

            st.session_state.quiz_score = None

            st.session_state.quiz_total = None

            st.session_state.quiz_percentage = None

            st.success(
                f"Quiz generated successfully! "
                f"{len(quiz)} questions available."
            )


    # ----------------------------------------------
    # Display Quiz
    # ----------------------------------------------

    if st.session_state.quiz is not None:

        quiz = st.session_state.quiz

        st.markdown("---")

        st.subheader(
            "📚 Answer the following questions"
        )


        # ------------------------------------------
        # Questions
        # ------------------------------------------

        answers = []


        for index, row in quiz.iterrows():

            st.markdown(
                f"### Q{index + 1}. "
                f"{row['question']}"
            )


            answer = st.radio(
                "Choose your answer:",
                [
                    f"A. {row['option_a']}",
                    f"B. {row['option_b']}",
                    f"C. {row['option_c']}",
                    f"D. {row['option_d']}"
                ],
                key=f"quiz_question_{index}"
            )


            answers.append(
                answer[0]
            )


            st.markdown("---")


        # ------------------------------------------
        # Submit Quiz
        # ------------------------------------------

        if st.button(
            "✅ Submit Quiz",
            type="primary",
            key="submit_quiz"
        ):

            # Calculate score

            score, total, percentage = calculate_score(
                quiz,
                answers
            )


            # Save result in session state

            st.session_state.quiz_score = score

            st.session_state.quiz_total = total

            st.session_state.quiz_percentage = percentage

            st.session_state.quiz_submitted = True


            # --------------------------------------
            # Display Result
            # --------------------------------------

            st.success(
                "🎉 Quiz submitted successfully!"
            )


            st.markdown("---")

            st.subheader(
                "📊 Your Quiz Result"
            )


            result_col1, result_col2 = st.columns(2)


            with result_col1:

                st.metric(
                    "Score",
                    f"{score}/{total}"
                )


            with result_col2:

                st.metric(
                    "Percentage",
                    f"{percentage:.1f}%"
                )


            st.progress(
                int(percentage)
            )


            # --------------------------------------
            # Performance Level
            # --------------------------------------

            level = get_performance_level(
                percentage
            )


            if percentage >= 80:

                st.success(
                    f"🏆 Performance Level: {level}"
                )


            elif percentage >= 60:

                st.info(
                    f"👍 Performance Level: {level}"
                )


            elif percentage >= 40:

                st.warning(
                    f"📚 Performance Level: {level}"
                )


            else:

                st.error(
                    f"⚠️ Performance Level: {level}"
                )


            # --------------------------------------
            # Personalized Recommendation
            # --------------------------------------

            st.markdown("---")

            st.subheader(
                "🎯 Personalized Recommendation"
            )


            if percentage >= 80:

                st.write(
                    "Excellent! You have a strong "
                    "understanding of this topic. "
                    "You can move to advanced concepts "
                    "and practical projects."
                )


            elif percentage >= 60:

                st.write(
                    "Good performance! Revise the "
                    "concepts you answered incorrectly "
                    "and practice more questions."
                )


            elif percentage >= 40:

                st.write(
                    "Your understanding is moderate. "
                    "We recommend revising the basic "
                    "concepts and attempting more "
                    "practice questions."
                )


            else:

                st.write(
                    "You need more practice. Start "
                    "with the fundamental concepts "
                    "and retake the quiz."
                )


# ==================================================
# TAB 3 - PERFORMANCE
# ==================================================

with performance_tab:

    st.header(
        "📊 Student Performance Analysis"
    )


    # ----------------------------------------------
    # Check Quiz Status
    # ----------------------------------------------

    if st.session_state.quiz_percentage is None:

        st.info(
            "📝 Complete a quiz to view your "
            "performance."
        )


    else:

        percentage = (
            st.session_state.quiz_percentage
        )

        score = st.session_state.quiz_score

        total = st.session_state.quiz_total


        # ------------------------------------------
        # Performance Level
        # ------------------------------------------

        level = get_performance_level(
            percentage
        )


        # ------------------------------------------
        # KPI Cards
        # ------------------------------------------

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Score",
                f"{score}/{total}"
            )


        with col2:

            st.metric(
                "Percentage",
                f"{percentage:.1f}%"
            )


        with col3:

            st.metric(
                "Performance",
                level
            )


        st.markdown("---")


        # ------------------------------------------
        # Personalized Recommendation
        # ------------------------------------------

        st.subheader(
            "🎯 Personalized Learning Recommendation"
        )


        if percentage >= 80:

            st.success(
                f"Excellent performance, "
                f"{student_name or 'Student'}! 🎉"
            )

            st.write(
                f"You have a strong understanding "
                f"of {course}. You can move to "
                "advanced topics and practical projects."
            )


        elif percentage >= 60:

            st.info(
                "👍 Good performance!"
            )

            st.write(
                "You have a reasonable understanding "
                "of the subject. Review intermediate "
                "concepts and practice more questions."
            )


        elif percentage >= 40:

            st.warning(
                "📚 Average performance."
            )

            st.write(
                "You should revise the fundamental "
                "concepts before moving to advanced "
                "topics."
            )


        else:

            st.error(
                "⚠️ Needs Improvement."
            )

            st.write(
                "We recommend revisiting the basic "
                "concepts and completing additional "
                "practice exercises."
            )


        st.markdown("---")


        # ------------------------------------------
        # Learning Plan
        # ------------------------------------------

        st.subheader(
            "📚 Recommended Learning Plan"
        )


        if percentage < 40:

            st.write(
                "1️⃣ Review basic concepts"
            )

            st.write(
                "2️⃣ Study beginner-level learning material"
            )

            st.write(
                "3️⃣ Practice simple exercises"
            )

            st.write(
                "4️⃣ Retake the quiz"
            )


        elif percentage < 60:

            st.write(
                "1️⃣ Revise fundamental concepts"
            )

            st.write(
                "2️⃣ Practice intermediate problems"
            )

            st.write(
                "3️⃣ Ask the chatbot for explanations"
            )

            st.write(
                "4️⃣ Retake the quiz"
            )


        elif percentage < 80:

            st.write(
                "1️⃣ Practice intermediate concepts"
            )

            st.write(
                "2️⃣ Solve real-world problems"
            )

            st.write(
                "3️⃣ Explore advanced topics"
            )

            st.write(
                "4️⃣ Complete a mini project"
            )


        else:

            st.write(
                "1️⃣ Start advanced concepts"
            )

            st.write(
                "2️⃣ Solve challenging problems"
            )

            st.write(
                "3️⃣ Build a real-world project"
            )

            st.write(
                "4️⃣ Explore research-level topics"
            )