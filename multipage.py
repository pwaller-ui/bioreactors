import streamlit as st

# Set page config ONCE here
st.set_page_config(page_title="Chemical Reactor Simulator", layout="wide")

from app_models import (
    model_cfstr_decay,
    model_cfstr_step,
    model_pfr_tracer,
    model_cstr_reaction,
    model_cstr_series,
    model_pfr_wehner
)
from quiz import run_quiz

st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to:", [
    "Home",
    "🎓 Interactive Quiz",
    "1. CFSTR Decay (No Input)",
    "2. CFSTR Step Increase",
    "3. PFR Tracer Dispersion",
    "4. CSTR Reaction (Transient/Steady-State)",
    "5. CSTRs in Series",
    "6. PFR Wehner-Wilhelm (Step/Dispersion)"
])

if selection == "Home":
    import os
    target_path = "app.py" if os.path.exists("app.py") else "streamlit_app/app.py"
    with open(target_path) as f:
        code = f.read()
    exec(code)
elif selection == "🎓 Interactive Quiz":
    run_quiz()
elif selection == "1. CFSTR Decay (No Input)":
    model_cfstr_decay()
elif selection == "2. CFSTR Step Increase":
    model_cfstr_step()
elif selection == "3. PFR Tracer Dispersion":
    model_pfr_tracer()
elif selection == "4. CSTR Reaction (Transient/Steady-State)":
    model_cstr_reaction()
elif selection == "5. CSTRs in Series":
    model_cstr_series()
elif selection == "6. PFR Wehner-Wilhelm (Step/Dispersion)":
    model_pfr_wehner()
