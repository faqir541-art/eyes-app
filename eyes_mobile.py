import streamlit as st

# --- CONFIGURATION: BIRMINGHAM 2025/2026 CONFIRMED RATES ---
# These are the specific BCC "Pass-through" rates effective April 2025
RATES = {
    "Under 2s (9m-23m)": 11.92,
    "2-year-olds": 8.51,
    "3 & 4-year-olds": 5.66,
    # Deprivation supplements vary by postcode band; these are the common lower/upper bounds
    "Deprivation (Band 1 - High)": 0.61, 
    "Deprivation (Band 3 - Low)": 0.08
}

# --- PAGE CONFIG ---
st.set_page_config(page_title="EyeS: Childminder Assist", page_icon="👁️", layout="centered")

# --- CUSTOM CSS FOR "APP-LIKE" FEEL ---
st.markdown("""
<style>
    .big-font { font-size:20px !important; font-weight: bold; }
    .stTabs [data-baseweb="tab-list"] { gap: 10px; }
    .stTabs [data-baseweb="tab"] { height: 50px; white-space: pre-wrap; background-color: #f0f2f6; border-radius: 5px; }
    .stTabs [aria-selected="true"] { background-color: #ff4b4b; color: white; }
</style>
""", unsafe_allow_html=True)

st.title("👁️ EyeS")
st.caption("Birmingham UK | 2025-2026 Framework")

# --- MAIN NAVIGATION ---
tab1, tab2, tab3, tab4 = st.tabs(["💷 Income", "👶 Ratio", "📋 Ofsted", "🔗 Nexus"])

# --- TAB 1: INCOME CALCULATOR (BIRMINGHAM SPECIFIC) ---
with tab1:
    st.header("Weekly Funding Calculator")
    st.info("Rates active April 2025 - March 2026")
    
    col1, col2 = st.columns(2)
    with col1:
        h_u2 = st.number_input("Hours: Under 2s", min_value=0.0, step=0.5, format="%.1f")
        h_2yo = st.number_input("Hours: 2-year-olds", min_value=0.0, step=0.5, format="%.1f")
    with col2:
        h_3yo = st.number_input("Hours: 3 & 4s", min_value=0.0, step=0.5, format="%.1f")
        dep_band = st.selectbox("Deprivation Band", ["None", "Low (Band 3)", "High (Band 1)"])

    # Calculate Supplement
    supp_rate = 0.0
    if dep_band == "Low (Band 3)": supp_rate = RATES["Deprivation (Band 3 - Low)"]
    if dep_band == "High (Band 1)": supp_rate = RATES["Deprivation (Band 1 - High)"]

    # Calculate Totals
    income_u2 = h_u2 * RATES["Under 2s (9m-23m)"]
    income_2yo = h_2yo * RATES["2-year-olds"]
    # Supplements usually apply to 3&4 year olds funding base
    income_3yo = h_3yo * (RATES["3 & 4-year-olds"] + supp_rate)

    total_weekly = income_u2 + income_2yo + income_3yo
    
    st.divider()
    st.markdown(f"<p class='big-font'>Est. Weekly: £{total_weekly:.2f}</p>", unsafe_allow_html=True)
    st.caption(f"Est. Monthly (x52/12): £{(total_weekly * 52 / 12):.2f}")

    with st.expander("Show Breakdown"):
        st.write(f"👶 **Under 2s:** £{RATES['Under 2s (9m-23m)']} x {h_u2} hrs = £{income_u2:.2f}")
        st.write(f"🧒 **2 Year Olds:** £{RATES['2-year-olds']} x {h_2yo} hrs = £{income_2yo:.2f}")
        st.write(f"🧑 **3 & 4 Year Olds:** (£{RATES['3 & 4-year-olds']} + £{supp_rate}) x {h_3yo} hrs = £{income_3yo:.2f}")

# --- TAB 2: RATIO CHECKER (EYFS 2025) ---
with tab2:
    st.header("Ratio Checker")
    st.caption("Standard EYFS Ratios (Domestic Premises)")
    
    # Inputs
    c_u1 = st.number_input("Children Under 1", 0, 3, 0)
    c_1to5 = st.number_input("Children 1-5 years", 0, 10, 0)
    c_5to8 = st.number_input("Children 5-8 years", 0, 10, 0)
    
    total_u5 = c_u1 + c_1to5
    total_u8 = total_u5 + c_5to8
    
    # Logic
    valid = True
    errors = []
    
    if c_u1 > 1:
        valid = False
        errors.append("❌ Maximum 1 child under 1 year old.")
    
    if total_u5 > 3:
        valid = False
        errors.append(f"❌ Maximum 3 children under 5 years (You have {total_u5}).")
        
    if total_u8 > 6:
        valid = False
        errors.append(f"❌ Maximum 6 children under 8 years (You have {total_u8}).")

    if valid:
        st.success("✅ Ratios Compliant")
        st.balloons()
    else:
        st.error("⚠️ Ratio Exceeded")
        for e in errors:
            st.write(e)

# --- TAB 3: OFSTED 2026 FRAMEWORK ---
with tab3:
    st.header("The New Report Card")
    st.warning("Remind: 'Outstanding' & 'Good' single labels are GONE.")
    
    st.subheader("The 5 Grading Areas")
    st.write("Inspectors now grade these 5 areas individually:")
    areas = ["Quality of Education", "Behaviour & Attitudes", "Personal Development", "Leadership & Management", "Inclusion (New!)"]
    for a in areas:
        st.markdown(f"- **{a}**")

    st.subheader("The New Grading Scale")
    st.success("🌟 Exceptional (Rare/High Bar)")
    st.success("✅ Strong Standard")
    st.info("🆗 Expected Standard")
    st.warning("⚠️ Needs Attention")
    st.error("🛑 Urgent Improvement")

    st.subheader("Safeguarding")
    st.markdown("Judged simply as: **Met** or **Not Met**")

# --- TAB 4: NEXUS PORTAL HELP ---
with tab4:
    st.header("Birmingham NEXUS Portal")
    st.write("Use this for headcount & funding claims.")
    
    with st.expander("How to claim funding"):
        st.write("1. Log in to Impulse NEXUS.")
        st.write("2. Go to **'Headcount Task'**.")
        st.write("3. Enter child DOB exactly (affects rate).")
        st.write("4. Submit before the 'Census Date' (usually 3rd Thursday of term).")
    
    st.info("Support Email: FamilyInformation@birmingham.gov.uk")
