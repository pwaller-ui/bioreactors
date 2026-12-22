import streamlit as st
import sys
import os

# Force absolute directory containing this script to be in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

# Set page config ONCE here at the absolute entrypoint of the app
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
    " Interactive Quiz",
    "1. CFSTR Decay (No Input)",
    "2. CFSTR Step Increase",
    "3. PFR Tracer Dispersion",
    "4. CSTR Reaction (Transient/Steady-State)",
    "5. CSTRs in Series",
    "6. PFR Wehner-Wilhelm (Step/Dispersion)"
])

if selection == "Home":
    target_path = os.path.join(current_dir, "app.py")
    with open(target_path) as f:
        code = f.read()
    exec(code)
elif selection == " Interactive Quiz":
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

# Cloud Container Rebuild Tag: 1.0.3
