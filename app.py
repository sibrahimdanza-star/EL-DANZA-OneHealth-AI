### What I improved and why

* Added a proper Home Dashboard: Four live summary cards, today's activity, a last-assessment summary and a copyable compound report make the app useful immediately.

* Strengthened One Health intelligence: Human, animal, crop and compound information are assessed together. Possible shared risks are clearly identified without pretending to confirm a medical or environmental cause.

* Improved safety and action guidance: Every assessment gives three practical next steps. Urgent symptoms receive an unmistakable emergency referral, while other results receive calm, appropriate guidance.

* Improved trust, privacy and accessibility: Clear disclaimers, optional photos that are not stored, transparent local referral limitations, readable contrast, larger controls and mobile-friendly spacing.

* Removed amateur presentation and misleading claims: Replaced the old generic introduction and unsupported facility naming with a professional About, How It Works, One Health, Trust & Safety and version identity. The app does not claim to send SMS, verify facilities or diagnose disease.

```python
import streamlit as st
import pandas as pd
import json
from datetime import datetime, date
from io import StringIO

# ============================================================
# LAFYRA
# By Betalife Digital Solutions
# ============================================================

st.set_page_config(
    page_title="LAFYRA | Community Health Intelligence",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================================
# BRAND SYSTEM
# ============================================================

NAVY = "#102D4A"
GREEN = "#16845B"
GOLD = "#D6A83E"
DARK = "#0F172A"
MUTED = "#475569"
LIGHT_BG = "#F3F7F5"
WHITE = "#FFFFFF"
BORDER = "#E1E9E4"
RED = "#C62828"
ORANGE = "#B96B0B"
PALE_RED = "#FFF0F0"
PALE_GREEN = "#EAF6EF"
PALE_GOLD = "#FFF7E8"

APP_TITLE = "LAFYRA"
APP_SUBTITLE = "Check Your Overall Environment — People, Animals, Crops & Water"
APP_FOOTER = "By Betalife Digital Solutions"
APP_VERSION = "LAFYRA v1.0"

# ============================================================
# CSS - HIGH CONTRAST, MOBILE-FIRST DESIGN
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', Arial, sans-serif !important;
        color: {DARK} !important;
    }}

    .stApp {{
        background: {LIGHT_BG} !important;
        color: {DARK} !important;
    }}

    .main .block-container {{
        max-width: 1250px;
        padding-top: 1.2rem;
        padding-bottom: 3rem;
    }}

    /* Default readable text */
    .stMarkdown, .stMarkdown p, .stMarkdown li,
    .stMarkdown span, .stMarkdown div,
    label, [data-testid="stCaptionContainer"] {{
        color: {DARK} !important;
    }}

    h1, h2, h3, h4, h5, h6 {{
        color: {NAVY} !important;
        font-weight: 750 !important;
    }}

    /* Brand header */
    .brand-header {{
        background: linear-gradient(125deg, {NAVY}, #194C65);
        padding: 30px 20px;
        border-radius: 18px;
        text-align: center;
        margin-bottom: 18px;
        border-bottom: 5px solid {GOLD};
    }}

    .brand-title {{
        color: #FFFFFF !important;
        font-size: 44px;
        font-weight: 800;
        letter-spacing: 5px;
        margin: 0;
    }}

    .brand-subtitle {{
        color: #FFFFFF !important;
        font-size: 15px;
        line-height: 1.6;
        margin-top: 10px;
        font-weight: 500;
    }}

    .brand-kicker {{
        color: #FFFFFF !important;
        font-size: 11px;
        letter-spacing: 2px;
        font-weight: 700;
        margin-bottom: 8px;
    }}

    /* Section headings */
    .section-heading {{
        color: {NAVY} !important;
        font-size: 23px;
        font-weight: 800;
        margin-top: 12px;
        margin-bottom: 10px;
    }}

    .section-description {{
        color: {MUTED} !important;
        font-size: 14px;
        line-height: 1.65;
        margin-bottom: 14px;
    }}

    /* General cards */
    .info-card, .dashboard-card, .risk-card,
    .summary-card, .action-card {{
        background: #FFFFFF !important;
        color: {DARK} !important;
        border: 1px solid {BORDER};
        border-radius: 13px;
        padding: 17px;
        margin: 9px 0;
        box-shadow: 0 2px 8px rgba(16,45,74,0.04);
    }}

    .info-card *, .dashboard-card *, .risk-card *,
    .summary-card *, .action-card * {{
        color: {DARK} !important;
    }}

    .dashboard-card {{
        min-height: 125px;
        border-top: 4px solid {GREEN};
    }}

    .dashboard-label {{
        color: {MUTED} !important;
        font-size: 13px;
        font-weight: 600;
    }}

    .dashboard-number {{
        color: {NAVY} !important;
        font-size: 34px;
        font-weight: 800;
        margin-top: 8px;
    }}

    .dashboard-icon {{
        font-size: 23px;
    }}

    /* Risk card */
    .risk-card {{
        text-align: center;
        padding: 22px;
    }}

    .risk-number {{
        color: {NAVY} !important;
        font-size: 44px;
        font-weight: 800;
    }}

    .risk-level {{
        color: #FFFFFF !important;
        display: inline-block;
        padding: 7px 20px;
        border-radius: 20px;
        font-weight: 800;
        font-size: 13px;
        margin-top: 8px;
    }}

    /* Status boxes */
    .urgent-box {{
        background: {PALE_RED} !important;
        color: {DARK} !important;
        border-left: 6px solid {RED};
        border-radius: 11px;
        padding: 17px;
        margin: 12px 0;
    }}

    .urgent-box * {{
        color: {DARK} !important;
    }}

    .urgent-box h3 {{
        color: {RED} !important;
    }}

    .safe-box {{
        background: {PALE_GREEN} !important;
        color: {DARK} !important;
        border-left: 6px solid {GREEN};
        border-radius: 11px;
        padding: 17px;
        margin: 12px 0;
    }}

    .safe-box * {{
        color: {DARK} !important;
    }}

    .safe-box h3 {{
        color: {GREEN} !important;
    }}

    .warning-box {{
        background: {PALE_GOLD} !important;
        color: {DARK} !important;
        border-left: 6px solid {GOLD};
        border-radius: 11px;
        padding: 17px;
        margin: 12px 0;
    }}

    .warning-box * {{
        color: {DARK} !important;
    }}

    .small-note {{
        color: {MUTED} !important;
        font-size: 12px;
        line-height: 1.6;
    }}

    /* Offline badge */
    .offline-badge {{
        display: block;
        background: #EAF6EF;
        color: #145C40 !important;
        border: 1px solid #B7DEC9;
        border-radius: 9px;
        padding: 12px 14px;
        font-size: 13px;
        font-weight: 700;
        margin: 12px 0;
    }}

    .offline-badge * {{
        color: #145C40 !important;
    }}

    /* Buttons */
    div.stButton > button,
    div.stDownloadButton > button,
    div[data-testid="stFormSubmitButton"] > button {{
        width: 100%;
        min-height: 49px;
        background: {GREEN} !important;
        color: #FFFFFF !important;
        border: 1px solid {GREEN} !important;
        border-radius: 10px;
        font-weight: 700;
        font-size: 14px;
        padding: 9px 14px;
    }}

    div.stButton > button *,
    div.stDownloadButton > button *,
    div[data-testid="stFormSubmitButton"] > button * {{
        color: #FFFFFF !important;
    }}

    div.stButton > button:hover,
    div.stDownloadButton > button:hover,
    div[data-testid="stFormSubmitButton"] > button:hover {{
        background: {NAVY} !important;
        border-color: {GOLD} !important;
        color: #FFFFFF !important;
    }}

    /* Metrics */
    div[data-testid="stMetric"] {{
        background: #FFFFFF !important;
        color: {DARK} !important;
        border: 1px solid {BORDER};
        border-radius: 11px;
        padding: 13px;
    }}

    div[data-testid="stMetric"] * {{
        color: {DARK} !important;
    }}

    div[data-testid="stMetricValue"] {{
        color: {NAVY} !important;
    }}

    /* Forms and inputs */
    div[data-testid="stForm"] {{
        background: #FFFFFF !important;
        color: {DARK} !important;
        border: 1px solid {BORDER};
        border-radius: 13px;
        padding: 16px;
    }}

    input, textarea {{
        color: {DARK} !important;
        background: #FFFFFF !important;
    }}

    div[data-baseweb="select"] *,
    div[data-baseweb="input"] *,
    div[data-baseweb="textarea"] * {{
        color: {DARK} !important;
    }}

    div[data-baseweb="input"],
    div[data-baseweb="textarea"] {{
        background: #FFFFFF !important;
    }}

    /* Tabs */
    button[data-baseweb="tab"] {{
        color: {DARK} !important;
        min-height: 45px;
    }}

    button[data-baseweb="tab"] p,
    button[data-baseweb="tab"] span {{
        color: {DARK} !important;
        font-weight: 650;
    }}

    button[data-baseweb="tab"][aria-selected="true"] {{
        border-bottom-color: {GREEN} !important;
    }}

    /* Tables */
    div[data-testid="stDataFrame"] {{
        background: #FFFFFF !important;
        border: 1px solid {BORDER};
        border-radius: 10px;
    }}

    /* Footer */
    .footer {{
        background: {NAVY} !important;
        color: #FFFFFF !important;
        text-align: center;
        padding: 22px;
        border-radius: 13px;
        margin-top: 35px;
        font-size: 13px;
        font-weight: 600;
    }}

    .footer, .footer * {{
        color: #FFFFFF !important;
    }}

    /* Sidebar */
    section[data-testid="stSidebar"] {{
        background: #FFFFFF !important;
    }}

    section[data-testid="stSidebar"] * {{
        color: {DARK} !important;
    }}

    /* Responsive */
    @media(max-width: 650px) {{
        .main .block-container {{
            padding-left: 0.8rem;
            padding-right: 0.8rem;
        }}

        .brand-title {{
            font-size: 34px;
        }}

        .brand-subtitle {{
            font-size: 13px;
        }}

        .brand-header {{
            padding: 22px 13px;
        }}

        .section-heading {{
            font-size: 20px;
        }}

        .info-card, .dashboard-card, .risk-card,
        .summary-card, .action-card {{
            padding: 13px;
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
        "about": "About LAFYRA",
        "language": "Choose Language",
        "location": "Your Location",
        "village": "Village",
        "ward": "Ward",
        "lga": "Local Government Area (LGA)",
        "state": "State",
        "country": "Country",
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
        "human_sick": "People",
        "animal_sick": "Animals",
        "crop_damaged": "Crop concerns",
        "guidance": "What To Do Now",
        "home_care": "Home Care Guidance",
        "emergency": "Emergency Referral",
        "save": "Save to Community Log",
        "export": "Export Community Log as CSV",
        "trend": "Community Risk Trend",
        "sms": "SMS Alert Preview",
        "disclaimer": "DEMO - For Education Only. Always see Doctor / Vet.",
        "no_entries": "No community entries yet. Your first check will appear here.",
        "clear": "Clear Community Log",
        "duration_today": "Today",
        "duration_1_3": "1-3 days",
        "duration_4_7": "4-7 days",
        "duration_week": "More than 1 week",
        "run_audit": "Assess Compound",
        "emergency_now": "Go to General Hospital NOW.",
        "submit": "Get Guidance"
    },
    "ha": {
        "home": "Gida",
        "human": "Lafiyar Mutane",
        "animal": "Lafiyar Dabbobi",
        "crop": "Lafiyar Amfanin Gona",
        "compound": "Binciken Harabar Gida",
        "help": "Nemo Wurin Taimako",
        "log": "Bayanan Al'umma",
        "about": "Game da LAFYRA",
        "language": "Zaɓi Harshe",
        "location": "Wurin da kake",
        "village": "Ƙauye",
        "ward": "Unguwa",
        "lga": "Ƙaramar Hukuma",
        "state": "Jiha",
        "country": "Ƙasa",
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
        "human_sick": "Mutane",
        "animal_sick": "Dabbobi",
        "crop_damaged": "Matsalar Amfanin Gona",
        "guidance": "Abin da za a yi yanzu",
        "home_care": "Kulawa a Gida",
        "emergency": "Gaggawa",
        "save": "Ajiye Bayani",
        "export": "Fitar da Bayanan CSV",
        "trend": "Canjin Haɗari a Al'umma",
        "sms": "Duban Saƙon SMS",
        "disclaimer": "DEMO - For Education Only. Always see Doctor / Vet.",
        "no_entries": "Babu bayanan al'umma tukuna.",
        "clear": "Share Bayanan Al'umma",
        "duration_today": "Yau",
        "duration_1_3": "Kwana 1-3",
        "duration_4_7": "Kwana 4-7",
        "duration_week": "Fiye da mako guda",
        "run_audit": "Duba Harabar Gida",
        "emergency_now": "Je Babban Asibiti YANZU.",
        "submit": "Nemi Shawara"
    },
    "fr": {
        "home": "Accueil",
        "human": "Santé humaine",
        "animal": "Santé animale",
        "crop": "Santé des cultures",
        "compound": "Audit du foyer",
        "help": "Trouver de l'aide",
        "log": "Journal communautaire",
        "about": "À propos de LAFYRA",
        "language": "Choisir la langue",
        "location": "Votre localisation",
        "village": "Village",
        "ward": "Quartier",
        "lga": "Collectivité locale",
        "state": "État",
        "country": "Pays",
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
        "human_sick": "Personnes",
        "animal_sick": "Animaux",
        "crop_damaged": "Problèmes de cultures",
        "guidance": "Que faire maintenant",
        "home_care": "Conseils à domicile",
        "emergency": "Orientation d'urgence",
        "save": "Enregistrer",
        "export": "Exporter en CSV",
        "trend": "Tendance des risques",
        "sms": "Aperçu SMS",
        "disclaimer": "DEMO - For Education Only. Always see Doctor / Vet.",
        "no_entries": "Aucune donnée communautaire pour le moment.",
        "clear": "Effacer le journal",
        "duration_today": "Aujourd'hui",
        "duration_1_3": "1 à 3 jours",
        "duration_4_7": "4 à 7 jours",
        "duration_week": "Plus d'une semaine",
        "run_audit": "Évaluer le foyer",
        "emergency_now": "Allez immédiatement à l'hôpital général.",
        "submit": "Obtenir des conseils"
    }
}

# ============================================================
# SESSION STATE
# ============================================================

DEFAULT_STATE = {
    "community_log": [],
    "human_records": [],
    "animal_records": [],
    "crop_records": [],
    "compound_data": {},
    "last_assessment": None,
    "last_assessment_date": None
}

for key, value in DEFAULT_STATE.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ============================================================
# SIDEBAR: LANGUAGE AND LOCATION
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
        "Your location is used to organise this session's records and referral guidance."
    )

LOCATION = {
    "Village": village,
    "Ward": ward,
    "LGA": lga,
    "State": state,
    "Country": country
}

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
# HELPER FUNCTIONS
# ============================================================

def today_string():
    return date.today().isoformat()

def add_log(
    category,
    description,
    risk_score=0,
    risk_level="LOW",
    shared_cause="Not identified"
):
    entry = {
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Day": today_string(),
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

def todays_count(records):
    return sum(
        1 for item in records
        if item.get("Day") == today_string()
    )

def calculate_risk(
    human_count,
    animal_count,
    crop_count,
    answers
):
    score = 0

    score += min(human_count, 5) * 9
    score += min(animal_count, 5) * 7
    score += min(crop_count, 5) * 5

    if answers.get("water") == "No":
        score += 15

    if answers.get("animal_room") == "No":
        score += 12

    if answers.get("handwashing") == "No":
        score += 8

    if answers.get("mosquito_net") == "No":
        score += 5

    if answers.get("dung") == "No":
        score += 7

    if answers.get("sharing") == "Yes":
        score += 12

    if human_count > 0 and animal_count > 0:
        score += 8

    if (
        human_count > 0
        and animal_count > 0
        and answers.get("water") == "No"
    ):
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
    causes = []

    both_human_and_animal = (
        human_count > 0 and animal_count > 0
    )

    if both_human_and_animal:
        if answers.get("water") == "No":
            causes.append(
                "Same Water Source: water safety needs attention."
            )

        if answers.get("sharing") == "Yes":
            causes.append(
                "Shared Living Space: people and animals may be sharing areas or containers."
            )

        if answers.get("dung") == "No":
            causes.append(
                "Poor Sanitation: animal waste may not be removed regularly."
            )

        if answers.get("animal_room") == "No":
            causes.append(
                "Shared Living Space: animal housing may be too close to sleeping areas."
            )

    else:
        if answers.get("water") == "No":
            causes.append(
                "Water Safety: drinking water protection needs attention."
            )

        if answers.get("sharing") == "Yes":
            causes.append(
                "Shared Living Space: separate animal and family areas."
            )

        if answers.get("dung") == "No":
            causes.append(
                "Poor Sanitation: improve animal waste management."
            )

    if answers.get("handwashing") == "No":
        causes.append(
            "Handwashing: access to soap and safe water needs improvement."
        )

    if crop_count > 0:
        causes.append(
            "Crop Environment: check water, soil and pest conditions with an extension officer."
        )

    if not causes:
        causes.append(
            "No clear shared environmental risk was identified from the information provided."
        )

    return causes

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
        "day": today_string(),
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
        (
            f"People: {human_count}; Animals: {animal_count}; "
            f"Crop concerns: {crop_count}"
        ),
        score,
        level,
        "; ".join(causes)
    )

def show_risk(score, level):
    colors = {
        "HIGH": RED,
        "MEDIUM": ORANGE,
        "LOW": GREEN
    }

    color = colors.get(level, GREEN)

    st.markdown(
        f"""
        <div class="risk-card">
            <div style="color:{DARK};font-weight:700;">
                COMPOUND RISK SCORE
            </div>
            <div class="risk-number">{score}</div>
            <div class="risk-level" style="background:{color};">
                {level}
            </div>
            <p style="color:{MUTED};font-size:13px;margin-top:12px;">
                A guidance indicator based on the information entered.
                It is not a medical diagnosis or validated outbreak prediction.
            </p>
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
            <h3>🚨 URGENT: GO TO GENERAL HOSPITAL NOW</h3>
            <p>
                Difficulty breathing, or a child under five with fever,
                diarrhoea and vomiting, requires urgent medical assessment.
            </p>
            <strong>Go to the nearest available General Hospital NOW.</strong>
            Do not wait for symptoms to become worse or for another app assessment.
        </div>
        """,
        unsafe_allow_html=True
    )

def show_home_guidance():
    st.markdown(
        """
        <div class="safe-box">
            <h3>🏠 Practical Care Guidance</h3>
            <ul>
                <li>Offer safe drinking water regularly.</li>
                <li>For diarrhoea, use correctly prepared ORS where available.</li>
                <li>Encourage rest and suitable food.</li>
                <li>Wash hands with soap after using the toilet and before preparing food.</li>
                <li>Keep drinking water covered and clean.</li>
                <li>Use mosquito nets while sleeping.</li>
                <li>Seek professional care if symptoms persist or become worse.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

def safe_photo_display(uploaded_file):
    if uploaded_file is not None:
        st.image(
            uploaded_file,
            caption="Photo preview — not stored in the community log.",
            use_container_width=True
        )

def show_action_plan(do_now, do_today, contact):
    st.markdown("### Your 3-Step Action Plan")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown(
            f"""
            <div class="action-card">
                <strong>1. DO NOW</strong>
                <p>{do_now}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="action-card">
                <strong>2. DO TODAY</strong>
                <p>{do_today}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="action-card">
                <strong>3. WHO TO CONTACT</strong>
                <p>{contact}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

def assessment_summary_text(result):
    location = result.get("location", {})

    lines = [
        "LAFYRA COMPOUND SUMMARY",
        f"Date: {result.get('date', '')}",
        (
            "Location: "
            f"{location.get('Village', '')}, "
            f"{location.get('Ward', '')}, "
            f"{location.get('LGA', '')}, "
            f"{location.get('State', '')}, "
            f"{location.get('Country', '')}"
        ),
        "",
        f"People recorded: {result.get('human', 0)}",
        f"Animals recorded: {result.get('animal', 0)}",
        f"Crop concerns: {result.get('crop', 0)}",
        f"Compound risk score: {result.get('score', 0)}/100",
        f"Risk level: {result.get('level', 'LOW')}",
        "",
        "Possible shared risk factors:"
    ]

    for cause in result.get("causes", []):
        lines.append(f"- {cause}")

    lines.extend([
        "",
        "This is a guidance summary, not a diagnosis.",
        "DEMO - For Education Only. Always see Doctor / Vet."
    ])

    return "\n".join(lines)

def record_for_today(records):
    return [
        item for item in records
        if item.get("Day") == today_string()
    ]

# ============================================================
# BRAND HEADER
# ============================================================

st.markdown(
    f"""
    <div class="brand-header">
        <div class="brand-kicker">BETALIFE DIGITAL SOLUTIONS</div>
        <div class="brand-title">{APP_TITLE}</div>
        <div class="brand-subtitle">{APP_SUBTITLE}</div>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="offline-badge">
        🟢 Running in Offline Smart Mode - Works Without Internet
    </div>
    """,
    unsafe_allow_html=True
)

# ============================================================
# NAVIGATION
# ============================================================

tab_names = [
    T["home"],
    T["human"],
    T["animal"],
    T["crop"],
    T["compound"],
    T["help"],
    T["log"],
    T["about"]
]

(
    home_tab,
    human_tab,
    animal_tab,
    crop_tab,
    compound_tab,
    help_tab,
    log_tab,
    about_tab
) = st.tabs(
    [
        "🏠 " + tab_names[0],
        "👨‍👩‍👧 " + tab_names[1],
        "🐐 " + tab_names[2],
        "🌽 " + tab_names[3],
        "🏡 " + tab_names[4],
        "📍 " + tab_names[5],
        "📊 " + tab_names[6],
        "🌿 " + tab_names[7]
    ]
)

# ============================================================
# HOME DASHBOARD
# ============================================================

with home_tab:
    st.markdown(
        '<div class="section-heading">Your Compound Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p class="section-description">
            One place to review people, animals, crops and the environment.
            Start with the area that needs attention.
        </p>
        """,
        unsafe_allow_html=True
    )

    human_today = todays_count(st.session_state.human_records)
    animal_today = todays_count(st.session_state.animal_records)
    crop_today = todays_count(st.session_state.crop_records)

    compound_today = sum(
        1 for item in st.session_state.community_log
        if (
            item.get("Category") == "Compound Assessment"
            and item.get("Day") == today_string()
        )
    )

    dashboard_items = [
        ("👨‍👩‍👧", "People checked today", human_today),
        ("🐐", "Animals checked today", animal_today),
        ("🌽", "Crop checks today", crop_today),
        ("🏠", "Compound assessments today", compound_today)
    ]

    columns = st.columns(4)

    for column, item in zip(columns, dashboard_items):
        with column:
            st.markdown(
                f"""
                <div class="dashboard-card">
                    <div class="dashboard-icon">{item[0]}</div>
                    <div class="dashboard-label">{item[1]}</div>
                    <div class="dashboard-number">{item[2]}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown("### How to Use LAFYRA in 60 Seconds")

    guide_columns = st.columns(3)

    with guide_columns[0]:
        st.markdown(
            """
            <div class="info-card">
                <h3>1. CHECK</h3>
                <p>
                    Enter information about people, animals, crops
                    and the compound.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with guide_columns[1]:
        st.markdown(
            """
            <div class="info-card">
                <h3>2. UNDERSTAND</h3>
                <p>
                    Review possible shared risks and the compound
                    risk guidance.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with guide_columns[2]:
        st.markdown(
            """
            <div class="info-card">
                <h3>3. TAKE ACTION</h3>
                <p>
                    Follow practical steps and contact the right
                    health, veterinary or agricultural service.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Start a Check")

    start_columns = st.columns(4)

    with start_columns[0]:
        st.markdown("**👨‍👩‍👧 People**")
        st.caption("Record a person's symptoms.")

    with start_columns[1]:
        st.markdown("**🐐 Animals**")
        st.caption("Record animal health concerns.")

    with start_columns[2]:
        st.markdown("**🌽 Crops**")
        st.caption("Check water, soil and pests.")

    with start_columns[3]:
        st.markdown("**🏠 Compound**")
        st.caption("Review shared living conditions.")

    st.markdown("### Last Assessment Summary")

    last_result = st.session_state.last_assessment

    if last_result:
        summary_columns = st.columns(3)

        summary_columns[0].metric(
            "Risk Score",
            f"{last_result['score']}/100"
        )

        summary_columns[1].metric(
            "Risk Level",
            last_result["level"]
        )

        summary_columns[2].metric(
            "Assessment Date",
            last_result["date"].split(" ")[0]
        )

        st.caption(
            "This summary remains available during the current app session."
        )

        st.text_area(
            "Compound summary",
            value=assessment_summary_text(last_result),
            height=210,
            key="home_summary_display"
        )

        st.button(
            "📋 Copy My Compound Summary",
            key="copy_summary",
            on_click=lambda: st.session_state.update(
                {
                    "copy_summary_text": assessment_summary_text(
                        st.session_state.last_assessment
                    )
                }
            )
        )

        if st.session_state.get("copy_summary_text"):
            st.code(
                st.session_state.copy_summary_text,
                language="text"
            )
            st.caption(
                "Select and copy the summary above to share with a PHC, Vet or through WhatsApp."
            )

    else:
        st.markdown(
            """
            <div class="info-card">
                <h3>No compound assessment yet</h3>
                <p>
                    Your latest assessment will appear here after you
                    complete the Compound Assessment.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Prevention Tips")

    prevention_columns = st.columns(2)

    with prevention_columns[0]:
        st.markdown(
            """
            <div class="safe-box">
                <strong>Clean water and hygiene</strong>
                <ul>
                    <li>Keep drinking water covered.</li>
                    <li>Wash hands with soap.</li>
                    <li>Use clean food and water containers.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

    with prevention_columns[1]:
        st.markdown(
            """
            <div class="safe-box">
                <strong>Animals and family protection</strong>
                <ul>
                    <li>Keep animal pens separate.</li>
                    <li>Keep animal feed clean and dry.</li>
                    <li>Remove animal waste regularly.</li>
                    <li>Use mosquito nets while sleeping.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True
        )

# ============================================================
# HUMAN HEALTH
# ============================================================

with human_tab:
    st.markdown(
        '<div class="section-heading">👨‍👩‍👧 Human Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Record symptoms to help decide what kind of professional care may be needed."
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

    st.caption(
        "Photo handling: the image is previewed in this session and is not added to the Community Log."
    )

    if human_submit:
        if not human_symptoms:
            st.warning("Please select at least one symptom.")
        else:
            record = {
                "Age": human_age,
                "Sex": human_sex,
                "Symptoms": human_symptoms,
                "Duration": human_duration,
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Day": today_string()
            }

            st.session_state.human_records.append(record)

            add_log(
                "Human Health",
                (
                    f"Age: {human_age}; Symptoms: "
                    f"{', '.join(human_symptoms)}; "
                    f"Duration: {human_duration}"
                )
            )

            st.success("Human health information recorded.")

            if emergency_check(human_age, human_symptoms):
                show_emergency()
                show_action_plan(
                    "Seek urgent medical help now. Do not wait for another assessment.",
                    "Follow the instructions of the receiving medical team.",
                    f"Nearest available General Hospital serving {lga} LGA."
                )
            else:
                show_home_guidance()
                show_action_plan(
                    "Offer safe drinking water, encourage rest and monitor symptoms.",
                    "Arrange a health assessment if symptoms persist, worsen or cause concern.",
                    f"Primary Healthcare Centre or General Hospital serving {lga} LGA."
                )

            st.caption(
                "A symptom check cannot determine the cause of illness. A qualified health professional must assess the person."
            )

# ============================================================
# ANIMAL HEALTH
# ============================================================

with animal_tab:
    st.markdown(
        '<div class="section-heading">🐐 Animal Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Record animal health concerns and identify appropriate veterinary next steps."
    )

    with st.form("animal_health_form"):
        animal_type = st.selectbox(
            T["animal_type"],
            ["Goat", "Cow", "Hen", "Sheep", "Dog", "Other"]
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
                "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "Day": today_string()
            }

            st.session_state.animal_records.append(record)

            add_log(
                "Animal Health",
                (
                    f"{animal_type}; Symptoms: "
                    f"{', '.join(animal_symptoms)}; "
                    f"Duration: {animal_duration}"
                )
            )

            st.success("Animal health information recorded.")

            st.markdown(
                """
                <div class="warning-box">
                    <h3>🐾 Animal Care Guidance</h3>
                    <ul>
                        <li>Separate the sick animal from healthy animals where possible.</li>
                        <li>Provide clean drinking water in a separate container.</li>
                        <li>Keep feed and water containers clean.</li>
                        <li>Do not give human medicine to animals.</li>
                        <li>Clean the animal's resting area.</li>
                        <li>Contact a qualified Veterinary Officer.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True
            )

            show_action_plan(
                "Separate the sick animal where safe and provide clean water.",
                "Clean its resting area and keep feed and water containers separate.",
                f"Veterinary Officer or veterinary service serving {lga} LGA."
            )

            st.info(
                "If several animals become sick together or an animal is severely ill, contact a veterinary professional promptly."
            )

# ============================================================
# CROP HEALTH
# ============================================================

with crop_tab:
    st.markdown(
        '<div class="section-heading">🌽 Crop Health Check</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Check crop condition, water, soil and pest concerns."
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
        crop_concern = (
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
            "Concern": crop_concern,
            "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "Day": today_string()
        }

        st.session_state.crop_records.append(crop_record)

        add_log(
            "Crop Health",
            (
                f"{crop_type}; Water: {crop_water}; "
                f"Soil: {crop_soil}; Pests: {crop_pests}; "
                f"Damage: {crop_damage}"
            )
        )

        if crop_concern:
            st.warning(
                "Some crop conditions may need professional attention."
            )
            show_action_plan(
                "Check affected plants and avoid spreading potentially contaminated plant material.",
                "Record where the problem appears and check water and soil conditions.",
                f"Agricultural Extension Officer serving {lga} LGA."
            )
            st.info(
                "Do not spray random chemicals. Ask an agricultural professional to identify the problem and recommend safe action."
            )
        else:
            st.success(
                "No major crop warning was identified from these answers."
            )
            show_action_plan(
                "Continue normal crop monitoring.",
                "Check water, soil and pest conditions regularly.",
                f"Contact an Agricultural Extension Officer if conditions change."
            )

# ============================================================
# COMPOUND AUDIT
# ============================================================

with compound_tab:
    st.markdown(
        '<div class="section-heading">🏠 Whole Compound Audit</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="info-card">
            <strong>Why this check matters</strong>
            <p>
                People, animals, crops and the environment can share
                water, soil and living spaces. Looking at these conditions
                together may help identify risks that a single check misses.
            </p>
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
            "Do people and animals share the same room, water pot or living space?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        audit_dung = st.radio(
            "Is animal dung removed every day?",
            YES_NO_UNKNOWN,
            horizontal=True
        )

        st.markdown("### 🦟 Family Protection")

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

        st.success("Compound audit information recorded.")

        labels = {
            "water": "Drinking water safety",
            "handwashing": "Handwashing with soap",
            "animal_room": "Animal and sleeping space separation",
            "sharing": "People and animal space sharing",
            "dung": "Daily removal of animal waste",
            "mosquito_net": "Children using mosquito nets"
        }

        for key, value in answers.items():
            if value == "Yes":
                st.success(f"✓ {labels[key]}: Yes")
            elif value == "No":
                st.error(f"⚠ {labels[key]}: Needs attention")
            else:
                st.info(f"? {labels[key]}: Not sure")

        st.markdown("### Practical Actions")

        actions = {
            "water": (
                audit_water,
                "Cover drinking water and keep it away from animals."
            ),
            "handwashing": (
                audit_hands,
                "Make soap and safe water available for handwashing."
            ),
            "animal_room": (
                audit_animal_room,
                "Create a separate, clean animal sleeping area."
            ),
            "sharing": (
                audit_sharing,
                "Separate animal sleeping areas, feeding containers and drinking water from family living areas."
            ),
            "dung": (
                audit_dung,
                "Remove animal dung regularly and dispose of it safely."
            ),
            "mosquito_net": (
                audit_net,
                "Help children sleep under suitable mosquito nets."
            )
        }

        for value, action in actions.values():
            if value == "No" or (
                value == "Yes"
                and action.startswith("Separate animal sleeping")
            ):
                st.write(f"• {action}")

        show_action_plan(
            "Cover drinking water and separate animals from family living areas.",
            "Improve handwashing, remove animal waste and review mosquito protection.",
            "A PHC, Veterinary Officer or relevant local environmental health service, depending on the concern."
        )

        st.caption(
            "The audit identifies possible environmental risks. It cannot confirm the cause of an illness."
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
    "Combine today's recorded checks with the latest compound audit."
)

if st.button(
    "🔍 Calculate Compound Risk Score",
    key="calculate_compound"
):
    human_today_records = record_for_today(
        st.session_state.human_records
    )

    animal_today_records = record_for_today(
        st.session_state.animal_records
    )

    crop_today_records = record_for_today(
        st.session_state.crop_records
    )

    human_count = len(human_today_records)
    animal_count = len(animal_today_records)

    crop_count = sum(
        1 for item in crop_today_records
        if item.get("Concern", False)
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

    col1.metric(T["human_sick"], human_count)
    col2.metric(T["animal_sick"], animal_count)
    col3.metric(T["crop_damaged"], crop_count)

    show_risk(score, level)

    st.markdown("### What the Risk Level Means")

    if level == "HIGH":
        st.markdown(
            """
            <div class="urgent-box">
                <h3>HIGH — PRIORITY ATTENTION</h3>
                <p>
                    Several risk indicators may be present.
                    Arrange prompt assessment by the relevant professionals.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        show_action_plan(
            "Address obvious water, sanitation and separation concerns safely.",
            "Arrange professional assessment without unnecessary delay.",
            "The relevant PHC, Veterinary Officer or Agricultural Extension Officer."
        )

    elif level == "MEDIUM":
        st.markdown(
            """
            <div class="warning-box">
                <h3>MEDIUM — TAKE PREVENTIVE ACTION</h3>
                <p>
                    Some conditions may need attention.
                    Improve the identified areas and monitor changes.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        show_action_plan(
            "Correct the identified hygiene, water or living-space concerns.",
            "Monitor people, animals and crops and arrange professional advice where needed.",
            "The relevant PHC, Veterinary Officer or Agricultural Extension Officer."
        )

    else:
        st.markdown(
            """
            <div class="safe-box">
                <h3>LOW — CONTINUE GOOD PRACTICES</h3>
                <p>
                    Fewer risk indicators were reported in this assessment.
                    Continue prevention and regular checks.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        show_action_plan(
            "Continue covering water and keeping living areas clean.",
            "Maintain handwashing, safe animal housing and regular monitoring.",
            "Contact a qualified professional if a health or crop concern appears."
        )

    st.markdown("### Possible Shared Risk Factors")

    for cause in causes:
        st.warning(cause)

    st.caption(
        "These are possible connections based on entered information, not confirmed causes of illness."
    )

    st.info(
        "Important: a low score does not mean that serious symptoms can be ignored. Emergency symptoms always need urgent care."
    )

    st.success("Compound assessment saved to the Community Log.")

# ============================================================
# FIND HELP
# ============================================================

with help_tab:
    st.markdown(
        '<div class="section-heading">📍 Find Help Nearby</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Choose the type of service that may be able to help."
    )

    st.markdown(
        f"""
        <div class="info-card">
            <strong>Current Area</strong>
            <p>
                Village: {village}<br>
                Ward: {ward}<br>
                LGA: {lga}<br>
                State: {state}<br>
                Country: {country}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    referral_options = {
        "People — Primary Healthcare": {
            "name": "Primary Healthcare Centre",
            "description": "For general health checks and non-emergency care.",
            "next": "Contact the relevant Giwa LGA health authority to confirm the nearest available PHC."
        },
        "People — Emergency": {
            "name": "General Hospital",
            "description": "For urgent medical assessment and emergency referral.",
            "next": "Go to the nearest available General Hospital. Do not delay urgent care while searching online."
        },
        "Animals — Veterinary": {
            "name": "Veterinary Officer or Veterinary Clinic",
            "description": "For sick goats, cows, sheep, hens and other animals.",
            "next": "Contact the Veterinary Officer or livestock services serving Giwa LGA."
        },
        "Crops — Agricultural Extension": {
            "name": "Agricultural Extension Officer",
            "description": "For crop damage, pests, soil and water concerns.",
            "next": "Contact the agricultural extension service serving Giwa LGA."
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
            <h3>{service['name']}</h3>
            <p>{service['description']}</p>
            <strong>Area:</strong>
            <p>{lga} LGA, {state} State, {country}</p>
            <strong>Next step:</strong>
            <p>{service['next']}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.warning(
        "Confirm locally before travelling. Facility addresses, contacts, staffing and opening hours have not been verified by this application."
    )

    st.markdown("### Emergency Guidance")

    st.error(
        "For difficulty breathing or another serious emergency, go to the nearest available General Hospital immediately."
    )

    st.markdown("### What LAFYRA Can Help You Do")

    st.write(
        "LAFYRA helps organise information and identify the type of service to contact. It does not provide ambulance dispatch, confirmed facility availability or professional referral."
    )

# ============================================================
# COMMUNITY LOG
# ============================================================

with log_tab:
    st.markdown(
        '<div class="section-heading">📊 Community Health Log</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Review records created during this app session."
    )

    if not st.session_state.community_log:
        st.markdown(
            """
            <div class="info-card">
                <h3>Your community log is ready</h3>
                <p>
                    No entries have been recorded yet.
                    Your health, animal, crop and compound checks will appear here.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        df = pd.DataFrame(
            st.session_state.community_log
        )

        st.markdown("### Community Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Entries", len(df))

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
                "This chart shows recorded guidance scores. It is not a medically validated outbreak forecast."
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

        st.markdown("### 📱 SMS Alert Preview")

        st.write(
            "Review how a community alert could look. No SMS is sent."
        )

        phone_number = st.text_input(
            "Phone number for preview",
            placeholder="+234..."
        )

        sms_message = st.text_area(
            "Alert message",
            value=(
                "LAFYRA: A community assessment has recorded a possible "
                "health or environmental risk. Please contact the "
                "appropriate health, veterinary or agricultural service "
                "for professional guidance."
            )
        )

        if st.button("📨 Preview SMS Alert"):
            if not phone_number.strip():
                st.warning("Enter a phone number to preview the message.")
            else:
                st.success("SMS message preview")

                st.markdown(
                    f"""
                    <div class="info-card">
                        <strong>To:</strong> {phone_number}
                        <p><strong>Message:</strong></p>
                        <p>{sms_message}</p>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.caption(
                    "No message has been sent. This feature is a preview only."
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
# ABOUT, HOW IT WORKS, ONE HEALTH AND TRUST
# ============================================================

with about_tab:
    st.markdown(
        '<div class="section-heading">About LAFYRA</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="info-card">
            <h3>One environment. Connected health.</h3>
            <p>
                LAFYRA is a community health guidance and environmental
                awareness platform designed to help families look at
                the conditions affecting people, animals, crops and water
                together.
            </p>
            <p>
                It helps users organise observations, recognise possible
                shared environmental risks, review practical prevention
                steps and understand which type of professional service
                may be appropriate.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### How LAFYRA Works")

    how_columns = st.columns(3)

    with how_columns[0]:
        st.markdown(
            """
            <div class="info-card">
                <h3>01 — Observe</h3>
                <p>
                    Record concerns involving people, animals, crops
                    and the compound environment.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with how_columns[1]:
        st.markdown(
            """
            <div class="info-card">
                <h3>02 — Understand</h3>
                <p>
                    Review possible connections involving water,
                    sanitation, living space and environmental conditions.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with how_columns[2]:
        st.markdown(
            """
            <div class="info-card">
                <h3>03 — Take Action</h3>
                <p>
                    Follow practical guidance and contact an appropriate
                    qualified health, veterinary or agricultural professional.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Why One Health Matters")

    st.markdown(
        """
        <div class="info-card">
            <p>
                Human health, animal health and the environment are connected.
                Water, sanitation, food, animal housing and land conditions
                can affect more than one part of a community.
            </p>
            <p>
                Looking at these areas together can help families notice
                possible risks earlier and seek the right professional advice.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Trust and Safety")

    st.markdown(
        """
        <div class="safe-box">
            <h3>Designed around responsible guidance</h3>
            <ul>
                <li>LAFYRA does not diagnose diseases.</li>
                <li>LAFYRA does not prescribe medicines or treatments.</li>
                <li>Risk scores are guidance indicators, not validated clinical predictions.</li>
                <li>Possible shared risks are not confirmed causes.</li>
                <li>Emergency symptoms require immediate professional attention.</li>
                <li>Do not give human medicine to animals.</li>
                <li>Do not use random chemicals on crops.</li>
                <li>Facility information must be confirmed locally before travelling.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Privacy and Information Handling")

    st.markdown(
        """
        <div class="info-card">
            <p>
                This version keeps records in the active Streamlit session.
                Records may be lost when the session ends or the app restarts.
            </p>
            <p>
                Uploaded photos are displayed for preview and are not added
                to the Community Log. Do not upload images containing
                unnecessary personal or sensitive information.
            </p>
            <p>
                Community Log exports are created only when the user
                requests a CSV download. Keep exported files secure.
            </p>
            <p>
                This version does not provide account-based access control,
                encrypted long-term storage or a verified clinical record system.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("### Product Identity")

    st.markdown(
        f"""
        <div class="info-card">
            <h3>LAFYRA</h3>
            <p>{APP_SUBTITLE}</p>
            <strong>{APP_VERSION}</strong>
            <p>{APP_FOOTER}</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ============================================================
# FINAL SAFETY DISCLAIMER
# ============================================================

st.divider()

st.markdown(
    """
    <div class="warning-box">
        <h3>⚕️ Health and Safety Notice</h3>
        <p>
            LAFYRA provides community guidance and environmental
            awareness. It is not a medical, veterinary or agricultural
            diagnostic service.
        </p>
        <ul>
            <li>It does not diagnose disease.</li>
            <li>It does not prescribe medicines.</li>
            <li>It does not replace qualified professionals.</li>
            <li>Do not delay emergency care because of a risk score.</li>
            <li>Always seek qualified help for serious or worsening concerns.</li>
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
        <div style="font-size:22px;font-weight:800;letter-spacing:3px;">
            LAFYRA
        </div>
        <div style="margin-top:8px;">
            {APP_SUBTITLE}
        </div>
        <div style="margin-top:15px;">
            {APP_VERSION} · {APP_FOOTER}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
```
