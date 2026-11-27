import pandas as pd
import random


# ==================================================
# LOAD QUIZ DATA
# ==================================================

def load_quiz_data():

    df = pd.read_csv(
        "data/quiz_data.csv",
        encoding="utf-8"
    )

    return df


# ==================================================
# GENERATE QUIZ
# ==================================================

def generate_quiz(
    topic="All",
    difficulty="All",
    number_of_questions=5
):

    df = load_quiz_data()


    # Filter topic

    if topic != "All":

        df = df[
            df["topic"].str.lower()
            == topic.lower()
        ]


    # Filter difficulty

    if difficulty != "All":

        df = df[
            df["difficulty"].str.lower()
            == difficulty.lower()
        ]


    # Check questions

    if len(df) == 0:

        return pd.DataFrame()


    # Number of questions

    number_of_questions = min(
        number_of_questions,
        len(df)
    )


    # Random questions

    quiz = df.sample(
        n=number_of_questions,
        random_state=random.randint(1, 10000)
    ).reset_index(drop=True)


    return quiz


# ==================================================
# CALCULATE SCORE
# ==================================================

def calculate_score(
    quiz,
    answers
):

    score = 0

    total = len(quiz)


    for index, row in quiz.iterrows():

        correct_answer = str(
            row["correct_answer"]
        ).strip().upper()


        user_answer = str(
            answers[index]
        ).strip().upper()


        if user_answer == correct_answer:

            score += 1


    percentage = (
        score / total
    ) * 100 if total > 0 else 0


    return (
        score,
        total,
        percentage
    )


# ==================================================
# PERFORMANCE LEVEL
# ==================================================

def get_performance_level(
    percentage
):

    if percentage >= 80:

        return "Excellent"


    elif percentage >= 60:

        return "Good"


    elif percentage >= 40:

        return "Average"


    else:

        return "Needs Improvement"