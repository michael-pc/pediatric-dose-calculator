import streamlit as st

# --- 1. App Design ---
st.set_page_config(page_title="Pediatric Dose Calculator", page_icon="💊")

st.title("🏥 Pediatric Dosage Calculator")
st.write("This tool helps pharmacists calculate safe pediatric dosages based on weight.")

# --- 2. User Inputs (Replacing 'input()') ---
# We use columns to make it look professional
col1, col2 = st.columns(2)

with col1:
    weight = st.number_input("Patient Weight (kg)", min_value=0.0, format="%.2f")
    dosage_per_kg = st.number_input("Dosage (mg/kg)", min_value=0.0, format="%.2f")

with col2:
    concentration = st.number_input("Concentration (mg/mL)", min_value=0.0, format="%.2f")

# --- 3. The Logic Function ---
def dose_calculator(weight, dosage_per_kg, concentration):
    if concentration == 0:
        return 0, "Error"
    
    total_dose = weight * dosage_per_kg
    total_volume = total_dose / concentration
    return total_volume

# --- 4. The Button & Output ---
if st.button("Calculate Safe Volume"):
    if concentration > 0 and weight > 0:
        volume = dose_calculator(weight, dosage_per_kg, concentration)
        
        st.divider() # Adds a nice visual line
        
        # Display the result
        st.metric(label="Calculated Volume", value=f"{volume:.1f} mL")
        
        # Safety Check Logic
        if volume > 15:
            st.error(f"⚠️ **High Volume Warning:** {volume:.1f} mL. Please split the dose or check the route.")
        else:
            st.success(f"✅ Volume is safe to administer.")
    else:
        st.warning("Please enter valid numbers greater than 0.")
