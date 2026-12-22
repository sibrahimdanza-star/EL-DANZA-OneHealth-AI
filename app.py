import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime, date
from io import BytesIO

# ============================================================
# LAFYRA
# By Betalife Digital Solutions
# ============================================================

st.set_page_config(
    page_title="LAFYRA",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# BRAND IDENTITY
# ============================================================

NAVY = "#102D4A"
GREEN = "#16845B"
GOLD = "#D6A83E"
LIGHT_BG = "#F3F7F5"
WHITE = "#FFFFFF"
RED = "#C62828"
ORANGE = "#E58B23"

APP_TITLE = "LAFYRA"
APP_SUBTITLE = "Check Your Overall Environment — People, Animals, Crops & Water"
APP_FOOTER = "By Betalife Digital Solutions"

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
    }}

    .stApp {{
        background-color: {LIGHT_BG};
    }}

    .main .block-container {{
        max-width: 1250px;
        padding-top: 1rem;
        padding-bottom: 3rem;
    }}

    .brand-header {{
        background: linear-gradient(125deg, {NAVY}, #194C65);
        padding: 27px 20px;
        border-radius: 17px;
        text-align: center;
        margin-bottom: 15px;
        border-bottom: 5px solid {GOLD};
    }}

    .brand-title {{
        color: white;
        font-size: 42px;
        font-weight: 800;
        letter-spacing: 5px;
        margin: 0;
    }}

    .brand-subtitle {{
        color: #E5F1EA;
        font-size: 14px;
        margin-top: 10px;
        font-weight: 500;
    }}

    .section-heading {{
        color: {NAVY};
        font-size: 23px;
        font-weight: 800;
        margin-top: 15px;
        margin-bottom: 10px;
    }}

    .info-card {{
        background: white;
        border-left: 5px solid {GREEN};
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }}

    .risk-card {{
        background: white;
        border-radius: 14px;
        padding: 20px;
        text-align: center;
        border: 1px solid #E0E8E3;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }}

    .risk-number {{
        font-size: 42px;
        font-weight: 800;
        color: {NAVY};
    }}

    .footer {{
        background: {NAVY};
        color: white;
        text-align: center;
        padding: 18px;
        border-radius: 12px;
        margin-top: 35px;
        font-size: 13px;
        font-weight: 600;
    }}

    div.stButton > button {{
        width: 100%;
        min-height: 48px;
        background-color: {GREEN};
        color: white;
        font-weight: 700;
        border: none;
        border-radius: 10px;
        font-size: 15px;
    }}

    div.stButton > button:hover {{
        background-color: {NAVY};
        color: white;
        border: 1px solid {GOLD};
    }}

    div[data-testid="stMetric"] {{
        background: white;
        border: 1px solid #E1E9E4;
        padding: 12px;
        border-radius: 10px;
    }}

    .small-note {{
        color: #64748B;
        font-size: 12px;
    }}

    .urgent-box {{
        background: #FFF0F0;
        border-left: 6px solid {RED};
        padding: 16px;
        border-radius: 10px;
        margin: 12px 0;
    }}

    .safe-box {{
        background: #EAF6EF;
        border-left: 6px solid {GREEN};
        padding: 16px;
        border-radius: 10px;
        margin: 12px 0;
    }}

    .warning-box {{
        background: #FFF7E8;
        border-left: 6px solid {GOLD};
        padding: 16px;
        border-radius: 10px;
        margin: 12px 0;
    }}

    @media(max-width: 600px) {{
        .brand-title {{
            font-size: 32px;
        }}
        .brand-subtitle {{
            font-size: 12px;
        }}
        .section-heading {{
            font-size: 19px;
        }}
    }}
    </style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# LANGUAGE SYSTEM
# ============================================================

LANGUAGES = {
    "English": "en",
    "Hausa": "ha",
    "Français": "fr"
}

TRANSLATIONS = {
    "en": {
        "home": "Home",
        "human": "Human Health",
        "animal": "Animal Health",
        "crop": "Crop Health",
        "compound": "Compound Audit",
        "help": "Find Help Nearby",
        "log": "Community Log",
        "language": "Choose Language",
        "location": "Your Location",
        "village": "Village",
        "ward": "Ward",
        "lga": "Local Government Area (LGA)",
        "state": "State",
        "country": "Country",
        "check": "Check",
        "submit": "Get Guidance",
        "age": "Age",
        "sex": "Sex",
        "male": "Male",
        "female": "Female",
        "symptoms": "Select Symptoms",
        "duration": "How long has this lasted?",
        "photo": "Optional Photo",
        "animal_type": "Animal Type",
        "crop_type": "Crop Type",
        "yes": "Yes",
        "no": "No",
        "unknown": "Not sure",
        "risk": "Compound Risk Score",
        "low": "LOW",
        "medium": "MEDIUM",
        "high": "HIGH",
        "human_sick": "Human Sick",
        "animal_sick": "Animals Sick",
        "crop_damaged": "Crops Damaged",
        "shared_cause": "Possible Shared Risk Factor",
        "guidance": "What To Do Now",
        "home_care": "Home Care Guidance",
        "emergency": "Emergency Referral",
        "save": "Save to Community Log",
        "export": "Export Community Log as CSV",
        "trend": "Community Risk Trend",
        "sms": "SMS Alert Demo",
        "disclaimer": "DEMO - For Education Only. Always see Doctor / Vet.",
        "not_diagnosis": "This tool does not diagnose disease or replace a qualified health professional.",
        "facility": "Recommended Referral Point",
        "no_entries": "No community entries yet.",
        "clear": "Clear Community Log",
        "duration_today": "Today",
        "duration_1_3": "1-3 days",
        "duration_4_7": "4-7 days",
        "duration_week": "More than 1 week",
        "run_audit": "Assess Compound",
        "emergency_now": "Go to General Hospital NOW. Do not wait.",
    },

    "ha": {
        "home": "Gida",
        "human": "Lafiyar Mutane",
        "animal": "Lafiyar Dabbobi",
        "crop": "Lafiyar Amfanin Gona",
        "compound": "Binciken Harabar Gida",
        "help": "Nemo Wurin Taimako",
        "log": "Bayanan Al'umma",
        "language": "Zaɓi Harshe",
        "location": "Wurin da kake",
        "village": "Ƙauye",
        "ward": "Unguwa",
        "lga": "Ƙaramar Hukuma",
        "state": "Jiha",
        "country": "Ƙasa",
        "check": "Duba",
        "submit": "Nemi Shawara",
        "age": "Shekaru",
        "sex": "Jinsi",
        "male": "Namiji",
        "female": "Mace",
        "symptoms": "Zaɓi Alamomin Rashin Lafiya",
        "duration": "Tsawon lokacin da abin ya ɗauka",
        "photo": "Ɗora Hoto (Ba dole ba)",
        "animal_type": "Nau'in Dabba",
        "crop_type": "Nau'in Amfanin Gona",
        "yes": "Eh",
        "no": "A'a",
        "unknown": "Ban sani ba",
        "risk": "Matsayin Haɗarin Gida",
        "low": "ƘASA",
        "medium": "MATSakaici",
        "high": "BABBA",
        "human_sick": "Mutanen da ba su da lafiya",
        "animal_sick": "Dabbobi marasa lafiya",
        "crop_damaged": "Amfanin gona da ya lalace",
        "shared_cause": "Abin da zai iya shafar su tare",
        "guidance": "Abin da za a yi yanzu",
        "home_care": "Shawarar Kulawa a Gida",
        "emergency": "Gaggawa",
        "save": "Ajiye Bayani",
        "export": "Fitar da Bayanan CSV",
        "trend": "Canjin Haɗari a Al'umma",
        "sms": "Gwajin Saƙon SMS",
        "disclaimer": "GWaji NE - Don Ilimi Kawai. A Koyaushe a ga Likita / Likitan Dabbobi.",
        "not_diagnosis": "Wannan manhaja ba ta gano cuta kuma ba ta maye gurbin ƙwararren ma'aikacin lafiya.",
        "facility": "Wurin da za a je",
        "no_entries": "Babu bayanan al'umma tukuna.",
        "clear": "Share Bayanan Al'umma",
        "duration_today": "Yau",
        "duration_1_3": "Kwana 1-3",
        "duration_4_7": "Kwana 4-7",
        "duration_week": "Fiye da mako guda",
        "run_audit": "Duba Harabar Gida",
        "emergency_now": "Je Babban Asibiti YANZU. Kada a jira.",
    },

    "fr": {
        "home": "Accueil",
        "human": "Santé humaine",
        "animal": "Santé animale",
        "crop": "Santé des cultures",
        "compound": "Audit du foyer",
        "help": "Trouver de l'aide",
        "log": "Journal communautaire",
        "language": "Choisir la langue",
        "location": "Votre localisation",
        "village": "Village",
        "ward": "Quartier",
        "lga": "Collectivité locale",
        "state": "État",
        "country": "Pays",
        "check": "Vérifier",
        "submit": "Obtenir des conseils",
        "age": "Âge",
        "sex": "Sexe",
        "male": "Homme",
        "female": "Femme",
        "symptoms": "Choisir les symptômes",
        "duration": "Depuis combien de temps ?",
        "photo": "Photo facultative",
        "animal_type": "Type d'animal",
        "crop_type": "Type de culture",
        "yes": "Oui",
        "no": "Non",
        "unknown": "Incertain",
        "risk": "Score de risque du foyer",
        "low": "FAIBLE",
        "medium": "MOYEN",
        "high": "ÉLEVÉ",
        "human_sick": "Personnes malades",
        "animal_sick": "Animaux malades",
        "crop_damaged": "Cultures endommagées",
        "shared_cause": "Facteur de risque commun possible",
        "guidance": "Que faire maintenant",
        "home_care": "Conseils à domicile",
        "emergency": "Orientation d'urgence",
        "save": "Enregistrer",
        "export": "Exporter en CSV",
        "trend": "Tendance des risques",
        "sms": "Démonstration SMS",
        "disclaimer": "DÉMO - À titre éducatif uniquement. Consultez toujours un médecin ou un vétérinaire.",
        "not_diagnosis": "Cet outil ne diagnostique pas les maladies et ne remplace pas un professionnel de santé.",
        "facility": "Service recommandé",
        "no_entries": "Aucune donnée communautaire.",
        "clear": "Effacer le journal",
        "duration_today": "Aujourd'hui",
        "duration_1_3": "1 à 3 jours",
        "duration_4_7": "4 à 7 jours",
        "duration_week": "Plus d'une semaine",
        "run_audit": "Évaluer le foyer",
        "emergency_now": "Allez immédiatement à l'hôpital général. N'attendez pas.",
    }
}

# ============================================================
# SESSION STATE
# ============================================================

if "community_log" not in st.session_state:
    st.session_state.community_log = []

if "human_records" not in st.session_state:
    st.session_state.human_records = []

if "animal_records" not in st.session_state:
    st.session_state.animal_records = []

if "crop_records" not in st.session_state:
    st.session_state.crop_records = []

if "last_assessment" not in st.session_state:
    st.session_state.last_assessment = None

if "compound_data" not in st.session_state:
    st.session_state.compound_data = {}

# ============================================================
# LANGUAGE AND LOCATION
# ============================================================

with st.sidebar:
    st.markdown("### 🌿 LAFYRA")

    language_name = st.selectbox(
        "Language / Harshe / Langue",
        list(LANGUAGES.keys())
    )

    lang = LANGUAGES[language_name]
    T = TRANSLATIONS[lang]

    st.divider()

    st.markdown(f"### 📍 {T['location']}")

    village = st.text_input(
        T["village"],
        value="Danzanfulani"
    )

    ward = st.text_input(
        T["ward"],
        value="Wazata Ward"
    )

    lga = st.text_input(
        T["lga"],
        value="Giwa"
    )

    state = st.text_input(
        T["state"],
        value="Kaduna"
    )

    country = st.text_input(
        T["country"],
        value="Nigeria"
    )

    st.caption(
        "You can change your location at any time."
    )

LOCATION = {
    "Village": village,
    "Ward": ward,
    "LGA": lga,
    "State": state,
    "Country": country
}

# ============================================================
# BRAND HEADER
# ============================================================

st.markdown(
    f"""
    <div class="brand-header">
        <div class="brand-title">LAFYRA</div>
        <div class="brand-subtitle">
            Check Your Overall Environment — People, Animals, Crops & Water
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <div class="info-card">
        <strong>🌍 Community Health Intelligence</strong><br>
        Check people, animals, crops and the environment together.
        Understand possible shared risks and find the right place for help.
    </div>
    """,
    unsafe_allow_html=True
)

st.info("🟢 Running in Offline Smart Mode - Works Without Internet")

st.warning(
    "DEMO - For Education Only. Always see Doctor / Vet. "
    "LAFYRA does not diagnose disease or replace qualified health professionals."
)

# ============================================================
# GENERAL DATA
# ============================================================

HUMAN_SYMPTOMS = [
    "Fever",
    "Cough",
    "Diarrhoea",
    "Vomiting",
    "Rash",
    "Headache",
    "Difficulty breathing",
    "Loss of appetite",
    "Weakness"
]

ANIMAL_SYMPTOMS = [
    "Fever",
    "Cough",
    "Diarrhoea",
    "Vomiting",
    "Loss of appetite",
    "Weakness",
    "Unusual behaviour",
    "Skin problem"
]

CROP_OPTIONS = [
    "Maize / Masara",
    "Tomato",
    "Rice",
    "Millet / Gero",
    "Sorghum / Dawa",
    "Beans",
    "Groundnut",
    "Cassava",
    "Vegetables",
    "Other"
]

DURATION_OPTIONS = [
    "Today",
    "1-3 days",
    "4-7 days",
    "More than 1 week"
]

SEX_OPTIONS = [
    "Male",
    "Female",
    "Unknown"
]

YES_NO_UNKNOWN = [
    "Yes",
    "No",
    "Not sure"
]

# ============================================================
# HELPERS
# ============================================================

def add_log(
    category,
    description,
    risk_score=0,
    risk_level="LOW",
    shared_cause="Not identified"
):
    entry = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Village": village,
        "Ward": ward,
        "LGA": lga,
        "State": state,
        "Country": country,
        "Category": category,
        "Description": description,
        "Risk Score": risk_score,
        "Risk Level": risk_level,
        "Possible Shared Risk": shared_cause
    }

    st.session_state.community_log.append(entry)


def calculate_risk(
    human_count,
    animal_count,
    crop_count,
    audit_answers
):
    score = 0

    score += human_count * 9
    score += animal_count * 7
    score += crop_count * 5

    if audit_answers.get("water") == "No":
        score += 15

    if audit_answers.get("animal_room") == "No":
        score += 12

    if audit_answers.get("handwashing") == "No":
        score += 8

    if audit_answers.get("mosquito_net") == "No":
        score += 5

    if audit_answers.get("dung") == "No":
        score += 7

    if audit_answers.get("sharing") == "Yes":
        score += 12

    if human_count > 0 and animal_count > 0:
        score += 8

    if human_count > 0 and animal_count > 0 and audit_answers.get("water") == "No":
        score += 8

    score = min(100, score)

    if score >= 65:
        level = "HIGH"
    elif score >= 30:
        level = "MEDIUM"
    else:
        level = "LOW"

    return round(score, 1), level


def identify_shared_cause(
    human_count,
    animal_count,
    crop_count,
    answers
):
    possible_causes = []

    if answers.get("water") == "No":
        possible_causes.append(
            "Possible water and sanitation risk / Ruwan sha"
        )

    if answers.get("sharing") == "Yes":
        possible_causes.append(
            "People and animals may be sharing the same environment"
        )

    if answers.get("animal_room") == "No":
        possible_causes.append(
            "Animal pen may be too close to the sleeping room"
        )

    if answers.get("handwashing") == "No":
        possible_causes.append(
            "Handwashing practice may need improvement"
        )

    if answers.get("dung") == "No":
        possible_causes.append(
            "Animal waste may not be removed regularly"
        )

    if crop_count > 0:
        possible_causes.append(
            "Possible crop water, soil or pest-related risk"
        )

    if not possible_causes:
        if human_count > 0 and animal_count > 0:
            possible_causes.append(
                "Human and animal illness reported together. "
                "A shared cause has not been confirmed."
            )
        else:
            possible_causes.append(
                "No clear shared environmental risk identified"
            )

    return possible_causes


def save_assessment(
    human_count,
    animal_count,
    crop_count,
    score,
    level,
    causes
):
    result = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "human": human_count,
        "animal": animal_count,
        "crop": crop_count,
        "score": score,
        "level": level,
        "causes": causes,
        "location": LOCATION.copy()
    }

    st.session_state.last_assessment = result

    add_log(
        "Compound Assessment",
        f"Human: {human_count}; Animals: {animal_count}; "
        f"Crops: {crop_count}",
        score,
        level,
        "; ".join(causes)
    )


def show_risk(score, level):
    if level == "HIGH":
        color = RED
    elif level == "MEDIUM":
        color = ORANGE
    else:
        color = GREEN

    st.markdown(
        f"""
        <div class="risk-card">
            <div style="color:#64748B;font-weight:600;">
                COMPOUND RISK SCORE
            </div>
            <div class="risk-number">{score}</div>
            <div style="
                background:{color};
                color:white;
                padding:7px 18px;
                display:inline-block;
                border-radius:20px;
                font-weight:800;
                margin-top:5px;">
                {level}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


def emergency_check(age, symptoms):
    breathing_problem = "Difficulty breathing" in symptoms

    young_child_warning = (
        age < 5
        and "Fever" in symptoms
        and "Diarrhoea" in symptoms
        and "Vomiting" in symptoms
    )

    return breathing_problem or young_child_warning


def show_emergency():
    st.markdown(
        """
        <div class="urgent-box">
            <h3 style="color:#C62828;">🚨 URGENT: SEEK MEDICAL HELP NOW</h3>
            Difficulty breathing or a child under 5 with fever,
            diarrhoea and vomiting needs urgent medical assessment.

            <br><br>
            <strong>Go to the nearest General Hospital NOW.</strong>
            Do not wait 48 hours.
        </div>
        """,
        unsafe_allow_html=True
    )


def show_home_guidance():
    st.markdown(
        """
        <div class="safe-box">
            <h3 style="color:#16845B;">🏠 WHAT TO DO NOW</h3>
            <ol>
                <li>Give the sick person clean, safe drinking water.</li>
                <li>For diarrhoea, use correctly prepared ORS where available.</li>
                <li>Encourage rest.</li>
                <li>Offer suitable food if the person can eat.</li>
                <li>Wash hands with soap after using the toilet and before food.</li>
                <li>Use mosquito nets while sleeping.</li>
                <li>Keep drinking water covered and clean.</li>
                <li>Seek medical help if symptoms continue or get worse.</li>
            </ol>
        </div>
        """,
        unsafe_allow_html=True
    )


def safe_photo_display(uploaded_file):
    if uploaded_file is not None:
        st.image(
            uploaded_file,
            caption="Photo preview - not saved in the community log",
            use_container_width=True
        )


# ============================================================
# MAIN NAVIGATION
# ============================================================

tab_names = [
    T["human"],
    T["animal"],
    T["crop"],
    T["compound"],
    T["help"],
    T["log"]
]

(
    human_tab,
    animal_tab,
    crop_tab,
    compound_tab,
    help_tab,
    log_tab
) = st.tabs(
    [
        "👨‍👩‍👧 " + tab_names[0],
        "🐐 " + tab_names[1],
        "🌽 " + tab_names[2],
        "🏠 " + tab_names[3],
        "📍 " + tab_names[4],
        "📊 " + tab_names[5]
    ]
)

# ============================================================
# TAB 1 - HUMAN HEALTH
# ============================================================

with human_tab:

    st.markdown(
        '<div class="section-heading">👨‍👩‍👧 Human Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Check how a family member is feeling. "
        "This helps identify possible health risks."
    )

    with st.form("human_health_form"):

        human_age = st.number_input(
            T["age"],
            min_value=0,
            max_value=120,
            value=25,
            step=1
        )

        human_sex = st.selectbox(
            T["sex"],
            SEX_OPTIONS
        )

        human_symptoms = st.multiselect(
            T["symptoms"],
            HUMAN_SYMPTOMS
        )

        human_duration = st.selectbox(
            T["duration"],
            DURATION_OPTIONS
        )

        human_photo = st.file_uploader(
            T["photo"],
            type=["jpg", "jpeg", "png"],
            key="human_photo"
        )

        human_submit = st.form_submit_button(
            "🔍 " + T["submit"]
        )

    safe_photo_display(human_photo)

    if human_submit:

        if not human_symptoms:
            st.warning("Please select at least one symptom.")

        else:

            record = {
                "Age": human_age,
                "Sex": human_sex,
                "Symptoms": human_symptoms,
                "Duration": human_duration,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            st.session_state.human_records.append(record)

            add_log(
                "Human Health",
                f"Age: {human_age}; "
                f"Symptoms: {', '.join(human_symptoms)}; "
                f"Duration: {human_duration}"
            )

            st.success("Human health information recorded.")

            if emergency_check(human_age, human_symptoms):
                show_emergency()

                st.error(
                    "Please do not delay seeking medical assessment."
                )

            else:
                show_home_guidance()

                st.info(
                    "Visit a PHC or General Hospital for proper assessment, "
                    "especially if symptoms continue or become worse."
                )

            st.markdown("### 📍 Where to go")

            st.write(
                "**People:** Visit a PHC or General Hospital "
                f"in {lga} LGA, {state}."
            )

            st.caption(
                "Facility availability and opening hours should be confirmed locally."
            )

# ============================================================
# TAB 2 - ANIMAL HEALTH
# ============================================================

with animal_tab:

    st.markdown(
        '<div class="section-heading">🐐 Animal Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Check sick animals before illness spreads to other animals."
    )

    with st.form("animal_health_form"):

        animal_type = st.selectbox(
            T["animal_type"],
            ["Goat", "Cow", "Hen", "Sheep", "Other"]
        )

        animal_age = st.number_input(
            "Animal age (months)",
            min_value=0,
            max_value=300,
            value=12
        )

        animal_sex = st.selectbox(
            T["sex"],
            SEX_OPTIONS,
            key="animal_sex"
        )

        animal_symptoms = st.multiselect(
            T["symptoms"],
            ANIMAL_SYMPTOMS,
            key="animal_symptoms"
        )

        animal_duration = st.selectbox(
            T["duration"],
            DURATION_OPTIONS,
            key="animal_duration"
        )

        animal_submit = st.form_submit_button(
            "🐾 " + T["submit"]
        )

    if animal_submit:

        if not animal_symptoms:
            st.warning("Please select the animal's symptoms.")

        else:

            record = {
                "Animal": animal_type,
                "Age Months": animal_age,
                "Sex": animal_sex,
                "Symptoms": animal_symptoms,
                "Duration": animal_duration,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
            }

            st.session_state.animal_records.append(record)

            add_log(
                "Animal Health",
                f"{animal_type}; Symptoms: "
                f"{', '.join(animal_symptoms)}; "
                f"Duration: {animal_duration}"
            )

            st.warning(
                "🐾 ANIMAL CARE GUIDANCE"
            )

            st.markdown(
                """
                <div class="warning-box">
                    <h3>What to do now</h3>
                    <ol>
                        <li>Isolate the sick animal from healthy animals.</li>
                        <li>Provide clean drinking water in a separate container.</li>
                        <li>Keep animal feed and water clean and separate.</li>
                        <li>Do not give human medicine to animals.</li>
                        <li>Clean the animal's resting area.</li>
                        <li>Contact a qualified Veterinary Officer or Vet Clinic.</li>
                    </ol>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.info(
                "If many animals become sick together, "
                "contact the Veterinary Officer immediately. "
                "This may require an outbreak investigation."
            )

            st.markdown("### 📍 Where to go")

            st.write(
                f"Contact the Veterinary Officer serving {lga} LGA, {state}."
            )

            st.caption(
                "Do not wait for a computer assessment if an animal is severely ill."
            )

# ============================================================
# TAB 3 - CROP HEALTH
# ============================================================

with crop_tab:

    st.markdown(
        '<div class="section-heading">🌽 Crop Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Check water, soil, pests and crop condition."
    )

    with st.form("crop_health_form"):

        crop_type = st.selectbox(
            T["crop_type"],
            CROP_OPTIONS
        )

        crop_water = st.radio(
            "Is the water clean and enough?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        crop_soil = st.radio(
            "Is the soil good and suitable?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        crop_pests = st.radio(
            "Are pests present?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        crop_damage = st.radio(
            "Is the crop damaged, yellow or drying?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        crop_submit = st.form_submit_button(
            "🌱 " + T["submit"]
        )

    if crop_submit:

        damaged = (
            crop_damage == "Yes"
            or crop_soil == "No"
            or crop_water == "No"
            or crop_pests == "Yes"
        )

        crop_record = {
            "Crop": crop_type,
            "Water": crop_water,
            "Soil": crop_soil,
            "Pests": crop_pests,
            "Damage": crop_damage,
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M")
        }

        st.session_state.crop_records.append(crop_record)

        add_log(
            "Crop Health",
            f"{crop_type}; Water: {crop_water}; "
            f"Soil: {crop_soil}; Pests: {crop_pests}; "
            f"Damage: {crop_damage}"
        )

        if (
            crop_pests == "Yes"
            and crop_soil == "No"
            and crop_water == "No"
        ):

            st.markdown(
                """
                <div class="urgent-box">
                    <h3>⚠️ Multiple Crop Risks Found</h3>
                    Pest presence, poor soil condition and water problems
                    are reported together.

                    <br><br>
                    Contact an Agricultural Extension Officer.
                    Do not spray random chemicals.
                </div>
                """,
                unsafe_allow_html=True
            )

        elif damaged:

            st.warning(
                "Some crop conditions need attention."
            )

            st.write(
                "Contact an Agricultural Extension Officer "
                "for proper field assessment."
            )

            st.write(
                "Do not use chemicals without proper advice."
            )

        else:

            st.success(
                "No major crop warning was identified from these answers."
            )

            st.write(
                "Continue checking water, soil and pest conditions regularly."
            )

        st.markdown("### 📍 Where to go")

        st.write(
            f"Contact an Agricultural Extension Officer serving {lga} LGA."
        )

# ============================================================
# TAB 4 - COMPOUND AUDIT
# ============================================================

with compound_tab:

    st.markdown(
        '<div class="section-heading">🏠 Whole Compound Audit</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="info-card">
            <strong>Why this check matters</strong><br>
            A family, animals, crops and the environment can share
            the same water, soil and living space.

            This check looks at the whole compound, not just one person.
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("compound_audit_form"):

        st.markdown("### 💧 Water and Cleanliness")

        audit_water = st.radio(
            "Is drinking water covered and separate from animals?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        audit_hands = st.radio(
            "Does the family wash hands with soap after toilet and before eating?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        st.markdown("### 🐐 Animals and Sleeping Space")

        audit_animal_room = st.radio(
            "Is the animal pen separate from the sleeping room?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        audit_sharing = st.radio(
            "Do hen, goat and child share the same room, water pot or soil?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        audit_dung = st.radio(
            "Is animal dung removed every day?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        st.markdown("### 🦟 Children and Protection")

        audit_net = st.radio(
            "Do children sleep under mosquito nets?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        audit_submit = st.form_submit_button(
            "🏠 " + T["run_audit"]
        )

    if audit_submit:

        answers = {
            "water": audit_water,
            "handwashing": audit_hands,
            "animal_room": audit_animal_room,
            "sharing": audit_sharing,
            "dung": audit_dung,
            "mosquito_net": audit_net
        }

        st.session_state.compound_data = answers

        st.success(
            "Compound audit information recorded."
        )

        problems = []

        for key, value in answers.items():

            if value == "No":
                problems.append(key)

        if problems:

            st.warning(
                f"{len(problems)} compound safety areas need attention."
            )

        else:

            st.success(
                "No negative answers were reported in this audit."
            )

        st.markdown("### Your Compound Safety Results")

        result_labels = {
            "water": "Drinking water safety",
            "handwashing": "Handwashing with soap",
            "animal_room": "Animal and sleeping space separation",
            "sharing": "People and animal space sharing",
            "dung": "Daily removal of animal waste",
            "mosquito_net": "Children using mosquito nets"
        }

        for key, value in answers.items():

            if value == "Yes":
                st.success(f"✓ {result_labels[key]}: Yes")

            elif value == "No":
                st.error(f"⚠ {result_labels[key]}: Needs attention")

            else:
                st.info(f"? {result_labels[key]}: Not sure")

        st.markdown("### Practical Actions")

        if audit_water == "No":
            st.write(
                "• Cover drinking water and keep it away from animals."
            )

        if audit_animal_room == "No":
            st.write(
                "• Create a separate, clean animal sleeping area."
            )

        if audit_hands == "No":
            st.write(
                "• Make sure soap and safe water are available for handwashing."
            )

        if audit_net == "No":
            st.write(
                "• Help children sleep under suitable mosquito nets."
            )

        if audit_dung == "No":
            st.write(
                "• Remove animal dung regularly and dispose of it safely."
            )

        if audit_sharing == "Yes":
            st.write(
                "• Separate animal sleeping areas, feeding containers "
                "and drinking water from family living areas."
            )

        st.info(
            "These are possible environmental risks. "
            "The audit cannot confirm the cause of an illness."
        )

# ============================================================
# COMPOUND RISK ASSESSMENT
# ============================================================

st.divider()

st.markdown(
    '<div class="section-heading">📊 Complete Compound Assessment</div>',
    unsafe_allow_html=True
)

st.write(
    "Combine the recorded human, animal, crop and compound information."
)

if st.button("🔍 Calculate Compound Risk Score", key="calculate_compound"):

    human_count = len(st.session_state.human_records)
    animal_count = len(st.session_state.animal_records)

    crop_count = sum(
        1 for item in st.session_state.crop_records
        if item["Damage"] == "Yes"
    )

    answers = st.session_state.compound_data

    score, level = calculate_risk(
        human_count,
        animal_count,
        crop_count,
        answers
    )

    causes = identify_shared_cause(
        human_count,
        animal_count,
        crop_count,
        answers
    )

    save_assessment(
        human_count,
        animal_count,
        crop_count,
        score,
        level,
        causes
    )

    st.markdown("### Compound Risk Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        T["human_sick"],
        human_count
    )

    col2.metric(
        T["animal_sick"],
        animal_count
    )

    col3.metric(
        T["crop_damaged"],
        crop_count
    )

    show_risk(score, level)

    st.markdown("### 🔎 Possible Shared Risk Factors")

    for cause in causes:
        st.warning(cause)

    st.caption(
        "These are possible connections, not confirmed causes of illness."
    )

    st.markdown("### What To Do Now")

    if level == "HIGH":

        st.error(
            "HIGH RISK: Arrange prompt assessment by the relevant "
            "health, veterinary or agricultural professionals."
        )

    elif level == "MEDIUM":

        st.warning(
            "MEDIUM RISK: Take the recommended safety actions "
            "and arrange appropriate professional assessment."
        )

    else:

        st.success(
            "LOW RISK: Continue good hygiene and regular checks. "
            "Seek help if anyone or any animal becomes sick."
        )

    st.markdown("### Referral Guide")

    st.markdown(
        """
        | Who needs help? | Where to go |
        |---|---|
        | Sick person | PHC / General Hospital |
        | Sick animal | Veterinary Clinic / Veterinary Officer |
        | Damaged crop | Agricultural Extension Officer |
        | Medical emergency | General Hospital immediately |
        """
    )

    st.info(
        "A low or medium score does not mean that it is safe to ignore "
        "serious symptoms. Emergency symptoms always need urgent care."
    )

    st.success("Compound assessment saved to the Community Log.")

# ============================================================
# TAB 5 - FIND HELP NEARBY
# ============================================================

with help_tab:

    st.markdown(
        '<div class="section-heading">📍 Find Help Nearby</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Choose the right service based on who needs help."
    )

    st.markdown(
        f"""
        <div class="info-card">
            <strong>Current Area</strong><br>
            Village: {village}<br>
            Ward: {ward}<br>
            LGA: {lga}<br>
            State: {state}<br>
            Country: {country}
        </div>
        """,
        unsafe_allow_html=True
    )

    referral_options = {
        "People - Primary Healthcare": {
            "name": "Giwa Primary Health Care Services",
            "description": "For general health checks and non-emergency care.",
            "contact": "Contact the Giwa LGA health authority to confirm the nearest PHC."
        },

        "People - Emergency": {
            "name": "Giwa General Hospital",
            "description": "For urgent medical assessment and emergency referral.",
            "contact": "Confirm emergency service availability locally. Do not delay urgent care while searching online."
        },

        "Animals - Veterinary": {
            "name": "Giwa LGA Veterinary Services",
            "description": "For sick goats, cows, sheep, hens and other animals.",
            "contact": "Contact the Giwa LGA Veterinary Officer or livestock department."
        },

        "Crops - Agricultural Extension": {
            "name": "Giwa Agricultural Extension Services",
            "description": "For crop damage, pests, soil and water problems.",
            "contact": "Contact the Agricultural Development Programme extension service serving Giwa."
        }
    }

    selected_service = st.selectbox(
        "Who needs help?",
        list(referral_options.keys())
    )

    service = referral_options[selected_service]

    st.markdown(
        f"""
        <div class="info-card">
            <h3 style="color:{NAVY};">{service['name']}</h3>
            <p>{service['description']}</p>
            <strong>Area:</strong> {lga} LGA, {state} State<br><br>
            <strong>Next step:</strong> {service['contact']}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.warning(
        "This demonstration directory does not confirm current facility "
        "addresses, phone numbers, staffing or opening hours. "
        "Confirm details with the relevant LGA authority before travelling."
    )

    st.markdown("### Emergency Guidance")

    st.error(
        "For difficulty breathing or other serious emergency symptoms, "
        "go to the nearest available General Hospital immediately."
    )

    st.markdown("### Referral Information")

    st.write(
        "LAFYRA helps families understand which type of service to contact. "
        "It does not replace professional referral or emergency transport."
    )

# ============================================================
# TAB 6 - COMMUNITY LOG
# ============================================================

with log_tab:

    st.markdown(
        '<div class="section-heading">📊 Community Health Log</div>',
        unsafe_allow_html=True
    )

    st.write(
        "View recorded checks and observe changes over time."
    )

    if not st.session_state.community_log:

        st.info(T["no_entries"])

    else:

        df = pd.DataFrame(
            st.session_state.community_log
        )

        st.markdown("### Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Entries",
            len(df)
        )

        col2.metric(
            "Human Health Entries",
            len(df[df["Category"] == "Human Health"])
        )

        col3.metric(
            "Animal Health Entries",
            len(df[df["Category"] == "Animal Health"])
        )

        st.markdown("### All Community Records")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### 📈 Community Risk Trend")

        assessment_df = df[
            df["Category"] == "Compound Assessment"
        ].copy()

        if not assessment_df.empty:

            assessment_df["Date"] = pd.to_datetime(
                assessment_df["Date"]
            )

            assessment_df = assessment_df.sort_values("Date")

            st.line_chart(
                assessment_df.set_index("Date")["Risk Score"],
                height=280
            )

            st.caption(
                "The chart shows recorded assessment scores. "
                "It does not represent a medically validated outbreak forecast."
            )

        else:

            st.info(
                "Complete a Compound Assessment to begin the risk trend chart."
            )

        st.markdown("### 📥 Export Community Log")

        csv_data = df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            label="⬇️ " + T["export"],
            data=csv_data,
            file_name="lafyra_community_log.csv",
            mime="text/csv",
            use_container_width=True
        )

        st.markdown("### 📱 SMS Alert Demo")

        st.write(
            "This is a demonstration of how an alert could appear. "
            "No SMS is actually sent."
        )

        phone_number = st.text_input(
            "Demo phone number",
            placeholder="+234..."
        )

        sms_message = st.text_area(
            "Alert message",
            value=(
                "LAFYRA ALERT: Your community assessment has recorded "
                "a health or environmental risk. Please contact the "
                "appropriate PHC, Veterinary Officer or Agricultural "
                "Extension Officer for guidance."
            )
        )

        if st.button("📨 Preview SMS Alert"):

            if not phone_number.strip():

                st.warning(
                    "Enter a phone number to preview the message."
                )

            else:

                st.success("SMS DEMO PREVIEW")

                st.markdown(
                    f"""
                    **To:** {phone_number}

                    **Message:**

                    {sms_message}
                    """
                )

                st.caption(
                    "Demonstration only. No message has been sent."
                )

        st.divider()

        if st.button(
            "🗑️ " + T["clear"],
            key="clear_log"
        ):

            st.session_state.community_log = []
            st.session_state.human_records = []
            st.session_state.animal_records = []
            st.session_state.crop_records = []
            st.session_state.last_assessment = None

            st.session_state.compound_data = {}

            st.rerun()

# ============================================================
# FINAL SAFETY INFORMATION
# ============================================================

st.divider()

st.markdown(
    """
    <div class="warning-box">
        <h3>⚕️ Important Health and Safety Notice</h3>

        <p>
        LAFYRA is a community health guidance and early-warning
        demonstration tool.
        </p>

        <ul>
            <li>It does not diagnose diseases.</li>
            <li>It does not prescribe medicines.</li>
            <li>It does not replace doctors, hospitals or veterinarians.</li>
            <li>Do not delay emergency care because of a risk score.</li>
            <li>Do not give human medicines to animals.</li>
            <li>Do not use random chemicals on crops.</li>
            <li>Always seek help from qualified professionals.</li>
        </ul>

        <strong>
        DEMO - For Education Only. Always see Doctor / Vet.
        </strong>
    </div>
    """,
    unsafe_allow_html=True
)

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    f"""
    <div class="footer">
        LAFYRA<br><br>
        {APP_FOOTER}
    </div>
    """,
    unsafe_allow_html=True
)