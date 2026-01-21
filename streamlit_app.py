import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Rahul Kota | Healthcare Utility",
    layout="centered",
)

# ================= SESSION STATE =================
if "theme" not in st.session_state:
    st.session_state.theme = "Dark"

# ================= SIDEBAR =================
st.sidebar.markdown("## ⚙️ Settings")

st.session_state.theme = st.sidebar.radio(
    "Theme",
    ["Light", "Dark"],
    index=1 if st.session_state.theme == "Dark" else 0
)

st.sidebar.markdown("---")

section = st.sidebar.selectbox(
    "🧰 Choose Tool",
    [
        "BMI Calculator",
        "Pediatric Dose Calculator",
        "Adult Dose Calculator",
        "Drug Information",
        "Clinical Notes"
    ]
)

# ================= THEME CSS =================
if st.session_state.theme == "Dark":
    st.markdown("""
    <style>
    html, body, .stApp {
        background-color: #0e1117 !important;
        color: #e6edf3 !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #0b0f14 !important;
    }

    label, span, p, div {
        color: #e6edf3 !important;
    }

    input, textarea {
        background-color: #161b22 !important;
        color: #e6edf3 !important;
        border: 1px solid #30363d !important;
        border-radius: 10px;
    }

    div[data-baseweb="select"] > div {
        background-color: #161b22 !important;
        color: #e6edf3 !important;
        border: 1px solid #30363d !important;
        border-radius: 10px;
    }

    ul[role="listbox"] {
        background-color: #161b22 !important;
    }

    ul[role="listbox"] li {
        color: #e6edf3 !important;
    }

    div.stButton > button {
        background: linear-gradient(90deg, #238636, #2ea043);
        color: white !important;
        border-radius: 12px;
        border: none;
        padding: 0.6em 1.2em;
        font-weight: 600;
    }

    hr { display: none; }
    </style>
    """, unsafe_allow_html=True)

else:  # 🌞 LIGHT MODE
    st.markdown("""
    <style>
    html, body, .stApp {
        background-color: #f5f7fb !important;
        color: #000000 !important;
    }

    section[data-testid="stSidebar"] {
        background-color: #ffffff !important;
    }

    label, span, p, div {
        color: #000000 !important;
    }

    input, textarea {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cccccc !important;
        border-radius: 10px;
    }

    div[data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: #000000 !important;
        border: 1px solid #cccccc !important;
        border-radius: 10px;
    }

    ul[role="listbox"] {
        background-color: #ffffff !important;
    }

    ul[role="listbox"] li {
        color: #000000 !important;
    }

    div.stButton > button {
        background: linear-gradient(90deg, #2e7df6, #4f9cff);
        color: white !important;
        border-radius: 12px;
        border: none;
        padding: 0.6em 1.2em;
        font-weight: 600;
    }

    hr { display: none; }
    </style>
    """, unsafe_allow_html=True)

# ================= HEADER =================
st.title("🩺 Rahul Kota – Healthcare Utility App")
st.caption("Clinical tools for quick reference · Educational use only")


# ---------------- BMI CALCULATOR ----------------
if section == "BMI Calculator":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 📊 BMI Calculator")
    st.caption("WHO adult BMI classification · Educational use only")

    col1, col2 = st.columns(2)

    with col1:
        weight = st.number_input(
            "⚖️ Weight (kg)",
            min_value=0.0,
            help="Enter body weight in kilograms"
        )

    with col2:
        height = st.number_input(
            "📏 Height (cm)",
            min_value=0.0,
            help="Enter height in centimeters"
        )

    st.divider()

    if st.button("🧮 Calculate BMI"):
        if height <= 0 or weight <= 0:
            st.error("Please enter valid weight and height values.")
        else:
            bmi = weight / ((height / 100) ** 2)

            st.success(f"*BMI:* {bmi:.2f}")

            if bmi < 18.5:
                st.warning("🟡 Underweight (WHO)")
                st.info("Possible nutritional deficiency. Consider dietary assessment.")
            elif bmi < 25:
                st.success("🟢 Normal weight (WHO)")
                st.info("Associated with lowest health risk in adults.")
            elif bmi < 30:
                st.warning("🟠 Overweight (WHO)")
                st.info("Increased risk of metabolic disorders.")
            else:
                st.error("🔴 Obese (WHO)")
                st.info("Higher risk of cardiovascular and metabolic diseases.")

            st.caption(
                "⚠️ BMI is a screening tool and does not account for muscle mass, "
                "fat distribution, or individual health factors."
            )

    st.markdown('</div>', unsafe_allow_html=True)


# ---- PEDIATRIC DOSE SECTION (NEW BLOCK) ----
elif section == "Pediatric Dose Calculator":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 👶 Pediatric Dose Calculator (Weight-based)")

    st.caption(
        "Educational reference only · Always verify with standard sources "
        "(BNF / Lexicomp / UpToDate)"
    )

    col1, col2 = st.columns(2)

    with col1:
        drug = st.text_input("💊 Drug name")
        weight = st.number_input("⚖️ Child weight (kg)", min_value=0.0)

    with col2:
        dose = st.number_input("📏 Dose (mg/kg/day)", min_value=0.0)
        frequency = st.selectbox(
            "⏱ Frequency",
            ["Once daily", "Twice daily", "Thrice daily"]
        )

    st.divider()

    if st.button("🧮 Calculate Dose"):
        if weight <= 0 or dose <= 0:
            st.error("Please enter valid weight and dose values.")
        else:
            total_daily_dose = weight * dose

            if frequency == "Once daily":
                per_dose = total_daily_dose
                freq_note = "1 dose per day"
            elif frequency == "Twice daily":
                per_dose = total_daily_dose / 2
                freq_note = "2 doses per day"
            else:
                per_dose = total_daily_dose / 3
                freq_note = "3 doses per day"

            st.success(f"🟢 *Total daily dose:* {total_daily_dose:.2f} mg")
            st.info(f"💊 *Dose per administration:* {per_dose:.2f} mg ({freq_note})")

            st.warning(
                "⚠️ This calculation is for *educational purposes only*.\n\n"
                "Final dosing depends on age, indication, renal/hepatic function, "
                "and clinical judgment."
            )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- ADULT DOSE CALCULATOR ----------------
elif section == "Adult Dose Calculator":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 🧑 Adult Dose Calculator")
    st.caption(
        "Educational reference · Dose adjustments may be required in renal impairment"
    )

    col1, col2 = st.columns(2)

    with col1:
        drug = st.text_input(
            "💊 Drug name",
            help="Enter the generic drug name"
        )

        standard_dose = st.number_input(
            "📏 Standard dose per administration (mg)",
            min_value=0.0,
            help="Usual adult single dose (from reference)"
        )

    with col2:
        frequency = st.selectbox(
            "⏱ Frequency",
            ["Once daily", "Twice daily", "Thrice daily"]
        )

        renal_status = st.selectbox(
            "🩺 Renal function",
            ["Normal", "Mild impairment", "Moderate impairment", "Severe impairment"]
        )

    st.divider()

    if st.button("🧮 Calculate Adult Dose"):

        if standard_dose <= 0:
            st.error("Please enter a valid standard dose.")
        else:
            # Frequency logic
            if frequency == "Once daily":
                daily_dose = standard_dose
                freq_note = "1 dose per day"
            elif frequency == "Twice daily":
                daily_dose = standard_dose * 2
                freq_note = "2 doses per day"
            else:
                daily_dose = standard_dose * 3
                freq_note = "3 doses per day"

            # Renal adjustment (educational approximation)
            adjustment_factor = 1.0

            if renal_status == "Mild impairment":
                adjustment_factor = 0.75
            elif renal_status == "Moderate impairment":
                adjustment_factor = 0.5
            elif renal_status == "Severe impairment":
                adjustment_factor = 0.25

            adjusted_daily_dose = daily_dose * adjustment_factor

            st.success(f"🟢 *Calculated daily dose:* {adjusted_daily_dose:.2f} mg")
            st.info(f"💊 *Dosing schedule:* {freq_note}")

            if renal_status != "Normal":
                st.warning(
                    f"⚠️ Dose adjusted for *{renal_status.lower()}* "
                    f"(approximate educational adjustment)."
                )

            st.caption(
                "⚠️ This tool provides *reference-based estimates only*.\n\n"
                "Actual dosing depends on indication, age, renal/hepatic function, "
                "drug-specific guidance, and clinical judgment."
            )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- DRUG INFORMATION ----------------
elif section == "Drug Information":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 💊 Drug Information (Commonly Used Medicines)")
    st.caption(
        "Educational reference · Commonly remembered drugs used in routine practice"
    )

    # Common drugs dictionary (educational & legit)
    drug_database = {
        "Paracetamol": {
            "Class": "Analgesic, Antipyretic",
            "Uses": "Fever, mild to moderate pain",
            "Adult Dose": "500–1000 mg every 6–8 hours",
            "Max Dose": "4 g/day (adult)",
            "Key Notes": "Hepatotoxic in overdose",
            "Source": "WHO / BNF"
        },
        "Pantoprazole": {
            "Class": "Proton Pump Inhibitor",
            "Uses": "GERD, peptic ulcer disease",
            "Adult Dose": "40 mg once daily",
            "Max Dose": "40 mg/day",
            "Key Notes": "Take before food",
            "Source": "BNF"
        },
        "Cetirizine": {
            "Class": "Second-generation antihistamine",
            "Uses": "Allergic rhinitis, urticaria",
            "Adult Dose": "10 mg once daily",
            "Max Dose": "10 mg/day",
            "Key Notes": "Minimal sedation",
            "Source": "BNF"
        },
        "Diclofenac": {
            "Class": "NSAID",
            "Uses": "Pain, inflammation",
            "Adult Dose": "50 mg 2–3 times daily",
            "Max Dose": "150 mg/day",
            "Key Notes": "GI & CV risk",
            "Source": "BNF"
        },
        "Amoxicillin": {
            "Class": "Beta-lactam antibiotic",
            "Uses": "Respiratory & ENT infections",
            "Adult Dose": "500 mg every 8 hours",
            "Max Dose": "3 g/day",
            "Key Notes": "Adjust in renal impairment",
            "Source": "BNF"
        },
        "Metformin": {
            "Class": "Biguanide",
            "Uses": "Type 2 diabetes mellitus",
            "Adult Dose": "500–1000 mg twice daily",
            "Max Dose": "2–3 g/day",
            "Key Notes": "Avoid in severe renal failure",
            "Source": "BNF"
        },
        "Amlodipine": {
            "Class": "Calcium channel blocker",
            "Uses": "Hypertension, angina",
            "Adult Dose": "5–10 mg once daily",
            "Max Dose": "10 mg/day",
            "Key Notes": "May cause pedal edema",
            "Source": "BNF"
        },
        "Atorvastatin": {
            "Class": "Statin",
            "Uses": "Dyslipidemia",
            "Adult Dose": "10–40 mg once daily",
            "Max Dose": "80 mg/day",
            "Key Notes": "Monitor liver enzymes",
            "Source": "BNF"
        },
        "Ondansetron": {
            "Class": "5-HT3 antagonist",
            "Uses": "Nausea & vomiting",
            "Adult Dose": "4–8 mg up to twice daily",
            "Max Dose": "16 mg/day",
            "Key Notes": "QT prolongation risk",
            "Source": "BNF"
        },
        "Omeprazole": {
            "Class": "Proton Pump Inhibitor",
            "Uses": "GERD, peptic ulcer disease",
            "Adult Dose": "20–40 mg once daily",
            "Max Dose": "40 mg/day",
            "Key Notes": "Long-term use → B12 deficiency",
            "Source": "BNF"
        }
    }

    selected_drug = st.selectbox(
        "🔍 Select a drug",
        list(drug_database.keys())
    )

    drug = drug_database[selected_drug]

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"*Drug class:* {drug['Class']}")
        st.success(f"*Uses:* {drug['Uses']}")
        st.warning(f"*Key note:* {drug['Key Notes']}")

    with col2:
        st.write(f"*Adult dose:* {drug['Adult Dose']}")
        st.write(f"*Maximum dose:* {drug['Max Dose']}")
        st.caption(f"📘 Source: {drug['Source']}")

    st.caption(
        "⚠️ This information is for *educational reference only*.\n\n"
        "Always verify doses and indications using authoritative sources "
        "(BNF, Lexicomp, WHO)."
    )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- CLINICAL NOTES ----------------
elif section == "Clinical Notes":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown("### 📝 Clinical Notes")
    st.caption(
        "Temporary session-based notes · Cleared on page refresh"
    )

    # Initialize session state for notes
    if "clinical_notes" not in st.session_state:
        st.session_state.clinical_notes = {}

    # Input fields
    note_title = st.text_input(
        "🧷 Note title",
        placeholder="e.g., Fever case – OPD"
    )

    note_content = st.text_area(
        "✍️ Clinical note",
        height=150,
        placeholder=(
            "Example:\n"
            "- Age: 45 years\n"
            "- Complaint: Fever x 3 days\n"
            "- Drug given: Paracetamol\n"
            "- Advice: Hydration, review if persists"
        )
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("💾 Save Note"):
            if note_title.strip() == "" or note_content.strip() == "":
                st.error("Please enter both a title and note content.")
            else:
                st.session_state.clinical_notes[note_title] = note_content
                st.success("Note saved for this session.")

    with col2:
        if st.button("🧹 Clear All Notes"):
            st.session_state.clinical_notes.clear()
            st.warning("All session notes cleared.")

    st.divider()

    # Display saved notes
    if st.session_state.clinical_notes:
        st.markdown("#### 📂 Saved Notes (This Session)")
        for title, content in st.session_state.clinical_notes.items():
            with st.expander(f"📌 {title}"):
                st.write(content)
    else:
        st.info("No notes saved yet in this session.")

    st.caption(
        "⚠️ Notes are *not stored permanently* and will be lost on refresh.\n\n"
        "Do not record patient-identifiable information."
    )

    st.markdown('</div>', unsafe_allow_html=True)

# ---------------- FOOTER ----------------
st.markdown("---")
st.caption("⚠️ Educational Tool Only • Not a Substitute for Clinical Judgment...!!!")
st.caption("© Created by Rahul Kota. All Rights Reserved.")
st.caption("Powered by GEN AI and Streamlit.")
