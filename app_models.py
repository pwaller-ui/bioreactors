import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import scipy.special as sp

def model_cfstr_decay():
    st.header("1. CFSTR Decay (No Input)")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Feed (F, C_in=0)    |~~~~~~~~~~~~~|
    -------------------> |    CFSTR    | -----------------> Outlet (F, C)
                         |  Volume (V) |
                         |  Conc. (C)  |
                         |_____________|
    """)
    
    st.markdown("**Transient Mass Balance Equation (No Inlet reactant):**")
    st.latex(r"V \frac{dC}{dt} = - F C")
    st.latex(r"C(t) = C_0 e^{-\frac{t}{\tau}} \quad \text{where} \quad \tau = \frac{V}{F}")

    V = st.slider("Reactor Volume (V) [L]", 10, 500, 100, key="v1")
    F = st.slider("Volumetric Flow Rate (F) [L/min]", 1, 50, 10, key="f1")
    C_initial = st.slider("Initial Concentration [mol/L]", 0.1, 10.0, 2.0, key="c_init1")

    tau = V / F
    t_max = 5 * tau
    t_points = np.linspace(0, t_max, 100)
    C_t = C_initial * np.exp(-t_points / tau)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_points, C_t, color='green', label='Concentration C(t) - Decay')
    ax.axhline(y=0.0, color='red', linestyle='--', label='Inlet Concentration (C_in = 0)')
    ax.set_xlabel('Time (min)')
    ax.set_ylabel('Concentration (mol/L)')
    ax.set_title('Exponential Decay in a CFSTR')
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)

def model_cfstr_step():
    st.header("2. CFSTR Step Increase in Inlet Concentration")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Feed (F, C_in)      |~~~~~~~~~~~~~|
    -------------------> |    CFSTR    | -----------------> Outlet (F, C)
                         |  Volume (V) |
                         |  Conc. (C)  |
                         |_____________|
    """)
    
    st.markdown("**Step Response Mass Balance Equation:**")
    st.latex(r"V \frac{dC}{dt} = F C_{in} - F C")
    st.latex(r"C(t) = C_{in} \left(1 - e^{-\frac{t}{\tau}}\right) + C_0 e^{-\frac{t}{\tau}}")

    V = st.slider("Reactor Volume (V) [L]", 100, 2000, 1000, key="v2")
    F = st.slider("Volumetric Flow Rate (F) [L/min]", 0.5, 20.0, 1.0, key="f2")
    C_in = st.slider("New Inlet Concentration (C_in) [mol/L]", 0.1, 10.0, 5.0, key="cin2")
    C_initial = st.slider("Initial Reactor Concentration (C_initial) [mol/L]", 0.0, 5.0, 1.0, key="c_init2")

    tau = V / F
    t_max = 5 * tau
    t_points = np.linspace(0, t_max, 100)
    C_t = C_in * (1 - np.exp(-t_points / tau)) + C_initial * np.exp(-t_points / tau)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_points, C_t, color='blue', label='Concentration C(t)')
    ax.axhline(y=C_initial, color='red', linestyle='--', label=f'Initial concentration ({C_initial})')
    ax.axhline(y=C_in, color='blue', linestyle='--', label=f'Inlet concentration ({C_in})')
    ax.set_xlabel('Time (min)')
    ax.set_ylabel('Concentration (mol/L)')
    ax.set_title('Response to a step increase in a CFSTR')
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)

def model_pfr_tracer():
    st.header("3. Advection-Dispersion Model for PFR Tracer Pulse")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Tracer Pulse (M)     _____________________________
    -------------------> [===  Plug Flow Reactor   ===] -----------------> Outlet C(L, t)
                         [=== Length (L), Area (A) ===]
                         -----------------------------
    """)
    
    st.markdown("**1D Advection-Dispersion Equation for an Impulse Tracer Injection:**")
    st.latex(r"\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2} - U \frac{\partial C}{\partial x}")
    st.latex(r"C(L,t) = \frac{M}{A \sqrt{4 \pi D t}} \exp\left( -\frac{(L - Ut)^2}{4 D t} \right)")

    L = st.slider("Reactor Length (L) [m]", 1.0, 50.0, 10.0, key="l3")
    Dia = st.slider("Reactor Diameter (Dia) [m]", 0.01, 1.0, 0.1, key="dia3")
    U = st.slider("Average Fluid Velocity (U) [m/s]", 0.01, 0.5, 0.05, key="u3")
    D = st.slider("Axial Dispersion Coefficient (D) [m^2/s]", 0.001, 0.05, 0.005, key="d3")
    M = st.slider("Mass of Tracer Injected (M) [mol]", 0.1, 5.0, 1.0, key="m3")

    A = np.pi * (Dia / 2) ** 2
    tau = L / U

    t_start = 0.5 * tau
    t_end = 2.0 * tau
    t_points = np.linspace(t_start, t_end, 500)

    C_outlet = np.zeros_like(t_points)
    for i, t in enumerate(t_points):
        if t > 0:
            denominator_sqrt = np.sqrt(4 * np.pi * D * t)
            exponent = -((L - U * t)**2) / (4 * D * t)
            C_outlet[i] = (M / (A * denominator_sqrt)) * np.exp(exponent)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_points, C_outlet, color='purple', label='Outlet Concentration C(L,t)')
    ax.axvline(x=tau, color='gray', linestyle='--', label=f'Ideal PFR Residence Time ({tau:.1f} s)')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Concentration')
    ax.set_title('Tracer Response at PFR Outlet (Advection-Dispersion)')
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)

def model_cstr_reaction():
    st.header("4. Steady-State & Transient Solutions for 1st-Order Reaction in a CFSTR")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Feed C_A_in (F)      |~~~~~~~~~~~~~|
    -------------------> |    CFSTR    | -----------------> Product C_A (F)
                         |   A -> B    |
                         | Rate = k*C_A|
                         |_____________|
    """)
    
    st.markdown("**Transient Reaction Mass Balance:**")
    st.latex(r"V \frac{dC_A}{dt} = F C_{A,in} - F C_A - k C_A V")
    st.markdown("**Analytical Solution:**")
    st.latex(r"C_A(t) = C_{A,ss} + (C_{A,0} - C_{A,ss}) e^{-\left(\frac{1}{\tau} + k\right)t} \quad \text{where} \quad C_{A,ss} = \frac{C_{A,in}}{1 + k\tau}")

    V = st.slider("Reactor Volume (V) [L]", 10, 500, 100, key="v4")
    F = st.slider("Volumetric Flow Rate (F) [L/min]", 1, 50, 10, key="f4")
    C_A_in = st.slider("Inlet Concentration of A [mol/L]", 0.1, 10.0, 2.0, key="cain4")
    k = st.slider("First-order rate constant (k) [1/min]", 0.01, 1.0, 0.1, key="k4")
    C_A_initial = st.slider("Initial Concentration [mol/L]", 0.0, 5.0, 0.5, key="cainit4")

    tau = V / F
    C_A_ss = C_A_in / (1 + k * tau)
    t_max = 5 * tau
    t_points = np.linspace(0, t_max, 200)
    C_A_transient = C_A_ss + (C_A_initial - C_A_ss) * np.exp(-(1/tau + k) * t_points)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_points, C_A_transient, color='blue', label='Transient Concentration C_A(t)')
    ax.axhline(y=C_A_ss, color='red', linestyle='--', label=f'Steady-State ({C_A_ss:.3f})')
    ax.axhline(y=C_A_in, color='green', linestyle=':', label=f'Inlet Concentration ({C_A_in})')
    ax.set_xlabel('Time (min)')
    ax.set_ylabel('Concentration of A (mol/L)')
    ax.set_title('CFSTR Transient Response to Steady-State with 1st-Order Reaction')
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)

def model_cstr_series():
    st.header("5. Steady-State CFSTRs in Series with Decay")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Feed C_A0    [Stage 1]       [Stage 2]               [Stage N]
    ----------> |~~~~~~~~~| --> |~~~~~~~~~| --> ... --> |~~~~~~~~~| ----------> Output C_AN
                | V_total |     | V_total |             | V_total |
                |   / N   |     |   / N   |             |   / N   |
                |_________|     |_________|             |_________|
    """)
    
    st.markdown("**Steady-State Outlet Concentration for Stage $i$:**")
    st.latex(r"C_{A,i} = \frac{C_{A,i-1}}{1 + k \tau_i} \quad \text{where} \quad \tau_i = \frac{V_{total}}{N \cdot F}")

    N = st.slider("Number of CFSTRs in series (N)", 1, 10, 3, key="n5")
    V_total = st.slider("Total Volume (V_total) [L]", 500, 5000, 3000, key="v5")
    F = st.slider("Volumetric Flow Rate (F) [L/min]", 10, 500, 100, key="f5")
    C_A0 = st.slider("Inlet Concentration to first CFSTR [mol/L]", 10, 200, 100, key="ca05")
    k = st.slider("First-order rate constant (k) [1/min]", 0.01, 0.5, 0.1, key="k5")

    V_i = V_total / N
    C_A_out_series = []
    C_A_in_current = C_A0

    for i in range(N):
        tau_i = V_i / F
        C_A_out = C_A_in_current / (1 + k * tau_i)
        C_A_out_series.append(C_A_out)
        C_A_in_current = C_A_out

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(range(1, N + 1), C_A_out_series, marker='o', linestyle='-', color='blue', label='Outlet Concentration')
    ax.axhline(y=C_A0, color='green', linestyle='--', label=f'Feed Inlet ({C_A0})')
    ax.set_xlabel('CFSTR Stage')
    ax.set_ylabel('Concentration (mol/L)')
    ax.set_title('Steady-State Concentration Profile across Series Stages')
    ax.set_xticks(range(1, N + 1))
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)

def model_pfr_wehner():
    st.header("6. PFR with Step Input and Axial Dispersion (Wehner-Wilhelm)")
    
    # Display Reactor Schematic & Equation
    st.subheader("Reactor Diagram & Equations")
    st.code("""
    Step Inlet (C_in)    ____________________________________
    -------------------> [=== PFR with Axial Dispersion   ===] -----------------> Output C(L, t)
                         [===    Wehner-Wilhelm Model     ===]
                         ------------------------------------
    """)
    
    st.markdown("**Analytical Solution for Step Change with Axial Dispersion:**")
    st.latex(r"\frac{C(L,t)}{C_{in}} = \frac{1}{2}\text{erf}\left[ \frac{1}{2}\sqrt{Pe}\frac{t - \tau}{\sqrt{t \tau}} \right] + \frac{1}{2}\exp(Pe)\text{erfc}\left[ \frac{1}{2}\sqrt{Pe}\frac{t + \tau}{\sqrt{t \tau}} \right]")
    st.latex(r"\text{where Peclet Number } Pe = \frac{U L}{D} \quad \text{and} \quad \tau = \frac{L}{U}")

    L = st.slider("Reactor Length (L) [m]", 1.0, 50.0, 10.0, key="l6")
    U = st.slider("Average Fluid Velocity (U) [m/s]", 0.01, 0.5, 0.05, key="u6")
    D = st.slider("Axial Dispersion Coefficient (D) [m^2/s]", 0.001, 0.05, 0.005, key="d6")
    C_in = st.slider("Inlet Concentration for Step [mol/L]", 0.1, 5.0, 1.0, key="cin6")

    Pe = (U * L) / D
    tau = L / U
    t_max = 3 * tau
    t_points = np.linspace(0.01, t_max, 500)

    C_outlet_ww = np.zeros_like(t_points)
    for i, t in enumerate(t_points):
        term1_arg = (1/2) * np.sqrt(Pe) * (t - tau) / np.sqrt(t * tau)
        term1 = 0.5 * (1 + sp.erf(term1_arg))

        term2_arg = (1/2) * np.sqrt(Pe) * (t + tau) / np.sqrt(t * tau)
        term2 = 0.5 * np.exp(Pe) * sp.erfc(term2_arg)

        C_outlet_ww[i] = C_in * (term1 + term2)

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(t_points, C_outlet_ww, color='darkorange', label='Outlet Concentration C(L,t)')
    ax.axvline(x=tau, color='gray', linestyle='--', label=f'Ideal PFR Residence Time ({tau:.1f} s)')
    ax.axhline(y=C_in, color='red', linestyle=':', label=f'Inlet Concentration ({C_in})')
    ax.set_xlabel('Time (s)')
    ax.set_ylabel('Concentration (mol/L)')
    ax.set_title('Wehner-Wilhelm Step Response with Axial Dispersion')
    ax.grid(True, linestyle=':')
    ax.legend()
    st.pyplot(fig)
