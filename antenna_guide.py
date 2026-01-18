import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Antenna Selection Guide", page_icon="📡")

# --- Logic to capture choices for the summary ---
if 'summary' not in st.session_state:
    st.session_state.summary = ""

st.title("📡 Antenna Selection Guide")
st.write("Find the right hardware for your wireless project.")

# --- Level 1 ---
location = st.selectbox("Where will the antenna be used?", ["Select an option", "Indoor", "Outdoor"])

result = ""
choices = f"Location: {location}\n"

if location == "Indoor":
    st.divider()
    indoor_type = st.selectbox("Select Antenna Type:", ["Select an option", "Rubber Ducky", "PCB", "Skip"])
    choices += f"Type: {indoor_type}\n"

    if indoor_type == "Rubber Ducky":
        freq = st.selectbox("Select Frequency:", ["8xx MHz", "9xx MHz", "2.4 GHz", "Skip"])
        result = f"Indoor Rubber Ducky Antenna ({freq})"
        
    elif indoor_type == "PCB":
        conn = st.selectbox("Select Connector:", ["MHF1 U.FL IPEX", "MHF4 Smaller IPEX", "Skip"])
        freq_pcb = st.selectbox("Select Frequency:", ["8xx MHz", "9xx MHz", "2.4 GHz", "Skip"])
        result = f"PCB Antenna ({conn}) at {freq_pcb}"
    
    elif indoor_type == "Skip":
        result = "General Indoor Antenna Selection (All Models)"

elif location == "Outdoor":
    st.divider()
    outdoor_app = st.selectbox("Select Application:", ["Select an option", "LoRa", "Cellular", "WiFi", "GPS"])
    choices += f"Application: {outdoor_app}\n"

    if outdoor_app == "LoRa":
        pattern = st.selectbox("Select Pattern:", ["Directional", "Omni Directional", "Skip"])
        if pattern == "Directional":
            result = "Outdoor LoRa Directional Antenna"
        elif pattern == "Omni Directional":
            gain = st.select_slider("Select Gain (dBi):", options=["3.0 dBi", "5.0 dBi", "5.8 dBi", "8.0 dBi"])
            result = f"Outdoor LoRa Omni Antenna - {gain}"
        elif pattern == "Skip":
            lora_range = st.radio("Select based on Range:", ["Standard Range", "Long Range"])
            result = f"LoRa Antenna Selection - {lora_range}"
    elif outdoor_app in ["Cellular", "WiFi", "GPS"]:
        result = f"Professional Outdoor {outdoor_app} Antenna"

# --- Output and Download ---
if result:
    st.success(f"**Recommendation:** {result}")
    
    # Prepare the download text
    report_text = f"""ANTENNA SELECTION REPORT
Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M')}
-------------------------------------------
{choices}
FINAL RECOMMENDATION: {result}
-------------------------------------------
If this is not the antenna you expected, please contact support.
"""
    
    st.download_button(
        label="📥 Download Recommendation (TXT)",
        data=report_text,
        file_name="antenna_recommendation.txt",
        mime="text/plain"
    )

    st.divider()
    st.write("### Not what you expected?")
    st.info("You can try again or contact us at support@example.com for further assistance.")
