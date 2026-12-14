import streamlit as st
from app_models import (
    model_cfstr_decay, 
    model_cfstr_step, 
    model_pfr_tracer, 
    model_cstr_reaction, 
    model_cstr_series, 
    model_pfr_wehner
)

st.sidebar.title("Navigation")
selection = st.sidebar.radio("Go to Model:", [
    "Home",
    "1. CFSTR Decay (No Input)",
    "2. CFSTR Step Increase",
    "3. PFR Tracer Dispersion",
    "4. CSTR Reaction (Transient/Steady-State)",
    "5. CSTRs in Series",
    "6. PFR Wehner-Wilhelm (Step/Dispersion)"
])

if selection == "Home":
    # Import local app script structure
    import os
    with open("streamlit_app/app.py") as f:
        code = f.read()
    exec(code)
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
