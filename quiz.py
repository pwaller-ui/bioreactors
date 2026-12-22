import streamlit as st
import random
import numpy as np

def run_quiz():
    st.header("⚗  Dynamic Reactor Engineering Quiz")
    st.markdown("**Instructions:** Below are randomized calculation and formula structure challenges. Use the simulator pages in the sidebar to visualize the reactions, test your formulas, and check your answers!")

    # Initialize random parameters once per quiz attempt
    if "quiz_seed_data" not in st.session_state or st.session_state.get("reset_quiz", False):
        # Question 1: CFSTR Residence Time (tau = V / F)
        v1 = random.choice([50, 100, 150, 200, 250])
        f1 = random.choice([5, 10, 25, 50])
        tau1 = v1 / f1

        # Question 2: CFSTR Steady-State Concentration with 1st-Order Reaction (C_A = C_Ain / (1 + k * tau))
        v2 = random.choice([100, 200, 300])
        f2 = 10
        c_in2 = random.choice([2.0, 4.0, 6.0])
        k2 = random.choice([0.05, 0.1, 0.2])
        tau2 = v2 / f2
        ans2 = c_in2 / (1 + k2 * tau2)

        # Question 3: 2 CSTRs in Series (C_A2 = C_A0 / (1 + k*tau_i)^2)
        v_total3 = random.choice([1000, 2000])
        f3 = 100
        c_in3 = random.choice([100, 200])
        k3 = 0.1
        v_i3 = v_total3 / 2
        tau_i3 = v_i3 / f3
        ans3 = c_in3 / ((1 + k3 * tau_i3) ** 2)

        # Question 4: PFR Tracer Transient Concentration C(L, t)
        m4 = random.choice([1.0, 2.0])
        dia4 = 0.1
        a4 = np.pi * (dia4 / 2) ** 2
        l4 = 10.0
        u4 = random.choice([0.1, 0.2])
        d4 = 0.01
        t4 = 40.0

        # Analytical calculation
        denom_sqrt = np.sqrt(4 * np.pi * d4 * t4)
        exponent = -((l4 - u4 * t4)**2) / (4 * d4 * t4)
        ans4 = (m4 / (a4 * denom_sqrt)) * np.exp(exponent)

        # Question 5: PFR Tracer Dispersion (Peclet number Pe = U * L / D)
        u5 = random.choice([0.02, 0.05, 0.10, 0.20])
        l5 = random.choice([10.0, 20.0, 40.0, 50.0])
        d5 = random.choice([0.002, 0.005, 0.01, 0.02])
        pe5 = (u5 * l5) / d5

        # Question 6 Setup: Residence Time Equation Match
        v6 = random.choice([80, 120, 160])
        f6 = random.choice([4, 8, 16])
        correct_eq6 = f"tau = {v6} / {f6}"
        distractors_eq6 = [
            f"tau = {f6} / {v6}",
            f"tau = {v6} * {f6}",
            f"tau = {v6} / ({f6} * 60)"
        ]

        # Question 7 Setup: Steady-State concentration Equation Match
        v7 = random.choice([150, 250])
        f7 = 10
        c_in7 = random.choice([3.0, 5.0])
        k7 = random.choice([0.05, 0.15])
        tau7 = v7 / f7
        correct_eq7 = f"C_A = {c_in7} / (1 + {k7} * {tau7:.1f})"
        distractors_eq7 = [
            f"C_A = {c_in7} * (1 + {k7} * {tau7:.1f})",
            f"C_A = {k7} / (1 + {c_in7} * {tau7:.1f})",
            f"C_A = {c_in7} / (1 + {k7} / {tau7:.1f})"
        ]

        # Question 8 Setup: Series Reactor concentration Equation Match
        v_total8 = random.choice([800, 1200])
        f8 = 50
        c_in8 = random.choice([50, 150])
        k8 = 0.2
        tau_i8 = (v_total8 / 2) / f8
        correct_eq8 = f"C_A2 = {c_in8} / (1 + {k8} * {tau_i8:.1f})^2"
        distractors_eq8 = [
            f"C_A2 = {c_in8} / (1 + {k8} * {v_total8 / f8:.1f})^2",
            f"C_A2 = {c_in8} * (1 + {k8} * {tau_i8:.1f})^2",
            f"C_A2 = {c_in8} / (1 + {k8} * {tau_i8:.1f})"
        ]

        st.session_state.quiz_seed_data = {
            "q1": {"v": v1, "f": f1, "correct": tau1},
            "q2": {"v": v2, "f": f2, "c_in": c_in2, "k": k2, "correct": ans2},
            "q3": {"v_total": v_total3, "f": f3, "c_in": c_in3, "k": k3, "correct": ans3},
            "q4": {"m": m4, "a": a4, "l": l4, "u": u4, "d": d4, "t": t4, "correct": ans4},
            "q5": {"u": u5, "l": l5, "d": d5, "correct": pe5},
            "q6": {"v": v6, "f": f6, "correct_eq": correct_eq6, "distractors": distractors_eq6},
            "q7": {"v": v7, "f": f7, "c_in": c_in7, "k": k7, "tau": tau7, "correct_eq": correct_eq7, "distractors": distractors_eq7},
            "q8": {"v_total": v_total8, "f": f8, "c_in8": c_in8, "k": k8, "tau_i": tau_i8, "correct_eq": correct_eq8, "distractors": distractors_eq8}
        }
        st.session_state.reset_quiz = False

    data = st.session_state.quiz_seed_data

    # Generate options dynamically with realistic distractors
    def get_options(correct_val, unit="", extended_options=False):
        if extended_options:
            options = [correct_val, correct_val * 0.4, correct_val * 1.8, correct_val * 0.1, correct_val * 2.5, correct_val + (1.2 if correct_val > 1 else 0.15)]
        else:
            options = [correct_val, correct_val * 0.5, correct_val * 2.0, correct_val + 1.5]
        options = sorted(list(set([round(x, 2) for x in options])))
        return [f"{x} {unit}".strip() for x in options]

    # Render Questions 1 to 5
    st.subheader("Question 1: CFSTR Residence Time")
    q1_text = f"A CFSTR has a volume of **{data['q1']['v']} L** and operates at a volumetric flow rate of **{data['q1']['f']} L/min**. What is its space time (residence time, &tau;) in minutes?"
    st.markdown(q1_text)
    q1_options = get_options(data['q1']['correct'], "min")
    ans1_user = st.radio("Select the correct space time:", q1_options, key="user_q1", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 2: Transient & Steady-State Reaction")
    q2_text = f"A CFSTR of **{data['q2']['v']} L** operates at a flow rate of **{data['q2']['f']} L/min** with an inlet reactant concentration of **{data['q2']['c_in']} mol/L**. If reactant A undergoes first-order decay with a rate constant $k = {data['q2']['k']} \\text{{ min}}^{{-1}}$, what is the final steady-state outlet concentration?"
    st.markdown(q2_text)
    q2_options = get_options(data['q2']['correct'], "mol/L")
    ans2_user = st.radio("Select the steady-state concentration:", q2_options, key="user_q2", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 3: Multiple Reactors in Series")
    q3_text = f"You are operating 2 identical CSTRs in series. The total combined volume is **{data['q3']['v_total']} L** and the volumetric flow rate is **{data['q3']['f']} L/min**. The inlet concentration of feed entering the first reactor is **{data['q3']['c_in']} mol/L**, and the reaction is first-order with $k = {data['q3']['k']} \\text{{ min}}^{{-1}}$. What is the outlet concentration leaving the second reactor?"
    st.markdown(q3_text)
    q3_options = get_options(data['q3']['correct'], "mol/L")
    ans3_user = st.radio("Select the second stage outlet concentration:", q3_options, key="user_q3", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 4: PFR Tracer Transient Concentration")
    q4_text = f"An impulse of **{data['q4']['m']} mol** of tracer is injected into a PFR of length **{data['q4']['l']} m** and diameter **0.1 m** (cross-sectional Area $A = {data['q4']['a']:.4f}\\text{{ m}}^2$). The average velocity is **{data['q4']['u']} m/s** and the axial dispersion coefficient is **{data['q4']['d']} m²/s**. What is the outlet tracer concentration $C(L,t)$ at time $t = {data['q4']['t']} \\text{{ s}}$?"
    st.markdown(q4_text)
    q4_options = get_options(data['q4']['correct'], "mol/m³", extended_options=True)
    ans4_user = st.radio("Select the transient concentration:", q4_options, key="user_q4", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 5: PFR Tracer Dispersion (Peclet Number)")
    q5_text = f"A tracer pulse experiment is conducted in a non-ideal Plug Flow Reactor (PFR) of length **{data['q5']['l']} m**. The average fluid velocity is **{data['q5']['u']} m/s** and the axial dispersion coefficient is estimated as **{data['q5']['d']} m²/s**. What is the dimensionless Peclet number ($Pe$) of this reactor system?"
    st.markdown(q5_text)
    q5_options = get_options(data['q5']['correct'], "")
    ans5_user = st.radio("Select the correct Peclet number:", q5_options, key="user_q5", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    # Formula Matching Questions 6 to 8
    st.subheader("Question 6: Formula Structure Match (Residence Time)")
    q6_text = f"A chemical reactor has a static fluid volume $V = {data['q6']['v']}\\text{{ L}}$ and operates with a flow rate $F = {data['q6']['f']}\\text{{ L/min}}$. Which formula maps these numerical parameters to find the residence time $\\tau$ correctly?"
    st.markdown(q6_text)
    q6_choices = sorted(list(set([data['q6']['correct_eq']] + data['q6']['distractors'])))
    ans6_user = st.radio("Choose the correctly mapped formulation:", q6_choices, key="user_q6", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 7: Formula Structure Match (SS CFSTR Reaction)")
    q7_text = f"A CFSTR is supplied with reactant concentration $C_{{A,in}} = {data['q7']['c_in']}\\text{{ mol/L}}$, operating with a reaction rate constant $k = {data['q7']['k']}\\text{{ min}}^{{-1}}$ and reactor space-time $\\tau = {data['q7']['tau']:.1f}\\text{{ min}}$. Identify the correct steady-state concentration equation structure with these parameters."
    st.markdown(q7_text)
    q7_choices = sorted(list(set([data['q7']['correct_eq']] + data['q7']['distractors'])))
    ans7_user = st.radio("Choose the correctly mapped SS equation:", q7_choices, key="user_q7", disabled=st.session_state.get("quiz_submitted", False))

    st.markdown("---")

    st.subheader("Question 8: Formula Structure Match (Series CFSTRs)")
    q8_text = f"For two identical CSTRs in series with an inlet concentration $C_{{A,0}} = {data['q8']['c_in8']}\\text{{ mol/L}}$, decay rate constant $k = {data['q8']['k']}\\text{{ min}}^{{-1}}$ and individual stage space-time $\\tau_i = {data['q8']['tau_i']:.1f}\\text{{ min}}$. Select the correct outlet concentration ($C_{{A,2}}$) formula structure."
    st.markdown(q8_text)
    q8_choices = sorted(list(set([data['q8']['correct_eq']] + data['q8']['distractors'])))
    ans8_user = st.radio("Choose the correctly mapped series equation:", q8_choices, key="user_q8", disabled=st.session_state.get("quiz_submitted", False))

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if not st.session_state.quiz_submitted:
        if st.button("Submit Answers"):
            st.session_state.quiz_submitted = True
            st.rerun()
    else:
        score = 0
        total_questions = 8

        # Q1-Q5 Grading
        q1_correct_str = f"{round(data['q1']['correct'], 2)} min"
        if ans1_user == q1_correct_str:
            score += 1
            st.success(f"✔  **Question 1 Correct!** \n\n **Formula:** $\\tau = V / F = {data['q1']['v']} / {data['q1']['f']} = {round(data['q1']['correct'], 2)}$ minutes.")
        else:
            st.error(f"✖  **Question 1 Incorrect.** Selected: {ans1_user}. Correct: {q1_correct_str}.")

        q2_correct_str = f"{round(data['q2']['correct'], 2)} mol/L"
        if ans2_user == q2_correct_str:
            score += 1
            st.success(f"✔  **Question 2 Correct!** \n\n **Formula:** $C_{{A,ss}} = C_{{A,in}} / (1 + k\\tau) = {data['q2']['c_in']} / (1 + {data['q2']['k']} \\times {data['q2']['v']/data['q2']['f']}) = {round(data['q2']['correct'], 2)}$ mol/L.")
        else:
            st.error(f"✖  **Question 2 Incorrect.** Selected: {ans2_user}. Correct: {q2_correct_str}.")

        q3_correct_str = f"{round(data['q3']['correct'], 2)} mol/L"
        if ans3_user == q3_correct_str:
            score += 1
            st.success(f"✔  **Question 3 Correct!** \n\n **Formula:** $C_{{A,2}} = C_{{A,0}} / (1 + k\\tau_i)^2$ where $\\tau_i = {data['q3']['v_total']/(2*data['q3']['f'])} = {round(data['q3']['correct'], 2)}$ mol/L.")
        else:
            st.error(f"✖  **Question 3 Incorrect.** Selected: {ans3_user}. Correct: {q3_correct_str}.")

        q4_correct_str = f"{round(data['q4']['correct'], 2)} mol/m³"
        if ans4_user == q4_correct_str:
            score += 1
            st.success(f"✔  **Question 4 Correct!** \n\n **Formula:** $C(L,t) = \\frac{{M}}{{A \\sqrt{{4 \\pi D t}}}} \\exp\\left(-\\frac{{(L-Ut)^2}}{{4Dt}}\\right) = {round(data['q4']['correct'], 2)}$ mol/m³.")
        else:
            st.error(f"✖  **Question 4 Incorrect.** Selected: {ans4_user}. Correct: {q4_correct_str}.")

        q5_correct_str = f"{round(data['q5']['correct'], 2)}"
        if ans5_user == q5_correct_str:
            score += 1
            st.success(f"✔  **Question 5 Correct!** \n\n **Formula:** $Pe = \\frac{{U L}}{{D}} = {round(data['q5']['correct'], 2)}$.")
        else:
            st.error(f"✖  **Question 5 Incorrect.** Selected: {ans5_user}. Correct: {q5_correct_str}.")

        # Q6-Q8 Equation matches validation
        if ans6_user == data['q6']['correct_eq']:
            score += 1
            st.success(f"✔  **Question 6 Correct!** Formulation: `{data['q6']['correct_eq']}`")
        else:
            st.error(f"✖  **Question 6 Incorrect.** Selected: `{ans6_user}`. Correct: `{data['q6']['correct_eq']}`")

        if ans7_user == data['q7']['correct_eq']:
            score += 1
            st.success(f"✔  **Question 7 Correct!** Formulation: `{data['q7']['correct_eq']}`")
        else:
            st.error(f"✖  **Question 7 Incorrect.** Selected: `{ans7_user}`. Correct: `{data['q7']['correct_eq']}`")

        if ans8_user == data['q8']['correct_eq']:
            score += 1
            st.success(f"✔  **Question 8 Correct!** Formulation: `{data['q8']['correct_eq']}`")
        else:
            st.error(f"✖  **Question 8 Incorrect.** Selected: `{ans8_user}`. Correct: `{data['q8']['correct_eq']}`")

        st.metric(label="Score", value=f"{score} / {total_questions}", delta=f"{(score/total_questions)*100:.0f}%")

        if st.button("Retake Quiz (New Numbers)"):
            st.session_state.quiz_submitted = False
            st.session_state.reset_quiz = True
            st.rerun()
