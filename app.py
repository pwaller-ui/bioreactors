import streamlit as st

st.set_page_config(page_title="Chemical Reactor Simulator", layout="wide")

st.title("🧪 Chemical Reactor Engineering Interactive Simulator")
st.markdown("""
Welcome to the Interactive Reactor Simulator! Select a model from the sidebar to explore different scenarios, adjust parameters dynamically, and visualize concentration profiles over time.

### Available Models:
1. **CFSTR Decay with No Input**: Model exponential purging of a reactor.
2. **CFSTR Step Increase**: Observe reactor response to a step-up inlet concentration.
3. **PFR Advection-Dispersion (Tracer)**: Evaluate physical tracer dispersion in non-ideal flow.
4. **CSTR Reaction (Transient to Steady-State)**: Observe reactor behavior during startup with a 1st-order reaction.
5. **CSTRs in Series**: Multi-stage series reactor decay analysis.
6. **PFR Wehner-Wilhelm (Step & Dispersion)**: Model a step input change under axial dispersion.
""")
