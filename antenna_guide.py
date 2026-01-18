import streamlit as st
from datetime import datetime

# --- Page Setup ---
st.set_page_config(page_title="Pro Antenna Selector", page_icon="📡", layout="centered")

# Custom CSS for a cleaner look
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stSelectbox { margin-bottom: 20px; }
    </style>
    """, unsafe_allow_html=True)

st.title("📡 Antenna Selection Guide")

# --- Step Tracking Logic ---
# We calculate progress based on how many selections have been made
total_steps = 4 
current_step = 0

# --- The Selection Logic ---

# STEP 1: Environment
category = st.selectbox("Step 1: Where will the antenna be used?", ["Select an option", "Indoor", "Outdoor"])

if category != "Select an option":
    current_step = 1
    st.divider()
    
    # STEP 2: Sub-Type
    if category == "Indoor":
        indoor_type = st.selectbox("Step 2: Select Antenna Type", ["Select an option", "Rubber Ducky", "PCB", "Skip (All Indoor)"])
        
        if indoor_type != "Select an option":
            current_step = 2
            
            # STEP 3: Frequency or Connector
            if indoor_type == "Rubber Ducky":
                freq = st.selectbox("Step 3: Select Frequency", ["Select an option", "8xx Mhz", "9xx Mhz", "2.4 Ghz", "Skip"])
                if freq != "Select an option":
                    current_step = 4 # End Path reached
                    final_sku = "SKU 10001, SKU 10002"
            
            elif indoor_type == "PCB":
                conn = st.selectbox("Step 3: Select Connector", ["Select an option", "MHF1 U.FL IPEX", "MHF4 Smaller IPEX", "Skip"])
                if conn != "Select an option":
                    current_step = 3
                    freq_pcb = st.selectbox("Step 4: Select Frequency", ["Select an option", "8xx Mhz", "9xx Mhz", "2.4 Ghz", "Skip"])
                    if freq_pcb != "Select an option":
                        current_step = 4 # End Path reached
                        final_sku = "SKU 10001, SKU 10002"
            
            elif indoor_type == "Skip (All Indoor)":
                current_step = 4
                final_sku = "SKU 10001, SKU 10002 (All Indoor Catalog)"

    elif category == "Outdoor":
        outdoor_app = st.selectbox("Step 2: Select Application", ["Select an option", "LoRa", "Cellular", "WiFi", "GPS"])
        
        if outdoor_app != "Select an option":
            current_step = 2
            
            if outdoor_app == "LoRa":
                lora_type = st.selectbox("Step 3: Select Pattern", ["Select an option", "Directional", "Omni Directional", "Skip"])
                
                if lora_type == "Directional":
                    current_step = 4
                    final_sku = "SKU 10001, SKU 10002"
                elif lora_type == "Omni Directional":
                    gain = st.selectbox("Step 4: Select Gain", ["Select an option", "3.0 dBi", "5.0 dBi", "5.8 dBi", "8.0 dBi"])
                    if gain != "Select an option":
                        current_step = 4
                        final_sku = "SKU 10001, SKU 10002"
                elif lora_type == "Skip":
                    current_step = 3
                    lora_range = st.selectbox("Step 4: Select Range", ["Select an option", "Standard Range", "Long Range"])
                    if lora_range != "Select an option":
                        current_step = 4
                        final_sku = "SKU 10001, SKU 10002"
            
            elif outdoor_app in ["Cellular", "WiFi", "GPS"]:
                current_step = 4
                final_sku = "SKU 10001, SKU 10002"

# --- UI PROGRESS BAR ---
progress_percentage = (current_step / total_steps)
st.sidebar.write(f"**Selection Progress: {int(progress_percentage*100)}%**")
st.sidebar.progress(progress_percentage)

# --- FINAL POP-UP / RESULT ---
if current_step == 4:
    st.balloons()
    st.info("### 🎯 Your Recommendation is Ready")
    st.success(f"**Recommended SKUs:** {final_sku}")
    
    st.warning("⚠️ **Note:** If this is not the antenna you expect, you can try again or contact us to assist you further.")
    
    # Download Button
    report = f"Antenna Report\nDate: {datetime.now()}\nSKUs: {final_sku}"
    st.download_button("📥 Download PDF/TXT Spec", data=report, file_name="antenna_choice.txt")

elif category == "Select an option":
    st.info("Please select an environment above to begin.")
