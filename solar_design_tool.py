import streamlit as st
import pandas as pd
import numpy as np

# 1 page configuration
st.set_page_config(
    page_title="Automated Solar PV sizer",
    layout="wide"
    )

# 2 PROJECT METADATE & DEVELOPER CREDENTIALS (OWNERSHIP VERIFICATION)
st.sidebar.markdown("### project credentials")
st.sidebar.markdown("**Developer:** Eng. Yaqeen jasim Alqasimi")
st.sidebar.markdown("**Specialization :** Control System & Automation Engineer")
st.sidebar.markdown("**Business Identity:** AutoEngine solutions")
st.sidebar.markdown("**Stateus:** Production Ready")
st.sidebar.markdown("----")


# 3 MAIN HEADER SECTION 
st.title("Automating Engineering Solutions : Solar PV Sizer")
st.sidebar.markdown("This software automates the mathmatrical sizing calculations for off-Grid Solar Pv System based on international electrical standards.")
st.sidebar.markdown("----")

# 4 CORE ENGINEERING CALCULATIONS FUNCTION
def calculate_Solar_sizing(daily_load_Kwh, peak_sun_hours, battery_days, dod, system_voltage):
    
    #total  energy needed considering 30% system losses
    total_energy_with_losses = daily_load_Kwh*1.30
    
    #Required solar pv capacity in kw
    required_pv_kw = total_energy_with_losses / peak_sun_hours
    
    
    #Required battery bank capacity in ah 
    required_battery_ah = (daily_load_Kwh*1000*battery_days)  /  (system_voltage*dod)
    
    #estimated inverter size with 25% safety factor
    suggested_inverter_kw= (daily_load_Kwh / 12) * 1.25

    return  required_pv_kw,required_battery_ah,suggested_inverter_kw, total_energy_with_losses
    



# TEMPORARY LOG FOR TERMINAL VERIFICATION
print("---Project Credentials and Logic Loaded Successfully -----")

# 5 SIDEBAR INPUT CONTROLS 
st.sidebar.markdown("###System Inputs")

daily_load_kwh = st.sidebar.number_input(
    label="Total Daily Load Consumption (kwh):",
    min_value=1.0,
    max_value=500.0,
    value=15.0,
    step=1.0
)

peak_su_hours = st.sidebar.slider(
    label="Peak Sun Hours (Hours/Day):",
    min_value=2.0,
    max_value=8.0,
    value=5.0,
    step=0.1
)


battery_days = st.sidebar.selectbox(
    label="Days of Autonomy (Backup Days):",
    options=[1, 2, 3, 4],
    index=1
)


dod = st.sidebar.slider(
    label="Max Depth of Discharge (DoD):",
    min_value=0.4,
    max_value=0.9,
    value=0.8,
    step=0.05
)


system_voltage = st.sidebar.selectbox(
    label="DC System Voltage (V):",
    options=[12, 24, 48],
    index=2
)

# 6 Dynamically Execute Calculations using User Inputs
results = calculate_Solar_sizing(
    daily_load_Kwh=daily_load_kwh,
    peak_sun_hours=peak_su_hours,
    battery_days=battery_days,
    dod=dod,
    system_voltage=system_voltage
)

if st.sidebar.button("Calculation"):
   col1, col2, col3 = st.columns(3)
   col1.metric("PV Array Capacity", f"{results['required_pv_kw']:.2f}KW")
   col2.metric("Battery Bank", f"{['required_battery_ah']:.2f}Ah")
   col3.metric("Inverter Rating", f"{results['suggested_inverter_Kw']:.2f}KW")

   st.info(f"Total Daily Energy Demand(including losses): {results['total_energy_kwh']:.2f}KWh")
else:
    st.write("Please adjust the sidebar inputs and click 'Calculate System Sizing' to see results.")




