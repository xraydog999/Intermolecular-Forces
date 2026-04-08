import streamlit as st

st.set_page_config(page_title="Intermolecular Forces Quiz", layout="centered")

st.title("Intermolecular Forces Quiz for Nursing Chemistry")
st.write("Answer all 10 questions and submit to see your score and feedback.")

# -----------------------------
# QUIZ DATA
# -----------------------------
questions = [
    {
        "question": "1. The weakest intermolecular force (IMF) is the:",
        "choices": [
            "A. London Dispersion Force",
            "B. Hydrogen Bond",
            "C. Dipole–dipole Force"
        ],
        "correct": "A"
    },
    {
        "question": "2. The IMF responsible for holding together the two rungs of the DNA double helix is the:",
        "choices": [
            "A. London Dispersion Force",
            "B. Hydrogen Bond",
            "C. Ionic Attraction"
        ],
        "correct": "B"
    },
    {
        "question": "3. Consider two NaCl molecules. The strongest IMF acting between them is the:",
        "choices": [
            "A. London Dispersion Force",
            "B. Dipole–dipole Force",
            "C. Hydrogen Bond"
        ],
        "correct": "B"
    },
    {
        "question": "4. Hydrocarbons only contain:",
        "choices": [
            "A. Carbon and hydrogen",
            "B. Carbon, hydrogen, and oxygen",
            "C. Carbon, hydrogen, and nitrogen"
        ],
        "correct": "A"
    },
    {
        "question": "5. All hydrocarbons are:",
        "choices": [
            "A. Polar",
            "B. Ionic",
            "C. Nonpolar"
        ],
        "correct": "C"
    },
    {
        "question": "6. The only IMF acting between two hydrocarbons is the:",
        "choices": [
            "A. Hydrogen Bond",
            "B. Dipole–dipole Force",
            "C. London Dispersion Force"
        ],
        "correct": "C"
    },
    {
        "question": "7. The strongest IMF acting between two water molecules is the:",
        "choices": [
            "A. London Dispersion Force",
            "B. Dipole–dipole Force",
            "C. Hydrogen Bond"
        ],
        "correct": "C"
    },
    {
        "question": "8. Technically speaking, the hydrogen bond is not a:",
        "choices": [
            "A. Chemical bond",
            "B. Type of IMF",
            "C. Force of attraction"
        ],
        "correct": "A"
    },
    {
        "question": "9. The strongest IMF acting between two HCl molecules is the:",
        "choices": [
            "A. Hydrogen Bond",
            "B. Dipole–dipole Force",
            "C. London Dispersion Force"
        ],
        "correct": "B"
    },
    {
        "question": "10. One would expect a strong, weak, or moderate attraction between a NaCl molecule and propane (a hydrocarbon):",
        "choices": [
            "A. Strong",
            "B. Moderate",
            "C. Weak"
        ],
        "correct": "C"
    }
]

# -----------------------------
# USER INPUT
# -----------------------------
st.subheader("Your Answers")

user_answers = []
for i, q in enumerate(questions):
    answer = st.radio(
        q["question"],
        q["choices"],
        index=None,
        key=f"q{i}"
    )
    user_answers.append(answer)

# -----------------------------
# SUBMIT BUTTON
# -----------------------------
if st.button("Submit Quiz"):
    if None in user_answers:
        st.warning("Please answer all questions before submitting.")
    else:
        score = 0
        st.subheader("Results")

        for i, q in enumerate(questions):
            user_choice = user_answers[i][0]  # first letter A/B/C
            correct_choice = q["correct"]

            if user_choice == correct_choice:
                score += 1
                st.success(f"Question {i+1}: Correct!")
            else:
                st.error(f"Question {i+1}: Incorrect. Correct answer is {correct_choice}.")

        st.write(f"### Your final score: **{score} / 10**")

        if score == 10:
            st.success("Excellent work! You mastered intermolecular forces.")
        elif score >= 7:
            st.info("Good job! Review the missed questions to strengthen your understanding.")
        else:
            st.warning("Keep practicing. Intermolecular forces take repetition to master.")
