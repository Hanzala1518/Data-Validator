"""
🏥 HEALTHCARE UI MASTERPIECE - Custom Styles
Futuristic, immersive healthcare dashboard styling
"""

def get_healthcare_styles():
    """Returns the complete CSS for the healthcare UI transformation"""
    return """
    <style>
    /* ========================================
       🎨 HEALTHCARE GRADIENT PALETTE
       ======================================== */
    :root {
        --vital-blue-start: #00D4FF;
        --vital-blue-mid: #0099CC;
        --vital-blue-end: #0066AA;
        --healing-green-start: #00FF88;
        --healing-green-mid: #00CC66;
        --healing-green-end: #009944;
        --pulse-red-start: #FF6B6B;
        --pulse-red-end: #EE5A52;
        --pearl-white: #F8FAFC;
        --pearl-gray: #E2E8F0;
        --deep-space: #0a1628;
        --glass-white: rgba(255, 255, 255, 0.1);
        --glass-border: rgba(255, 255, 255, 0.2);
        --neon-glow: 0 0 20px rgba(0, 212, 255, 0.5);
        --success-glow: 0 0 20px rgba(0, 255, 136, 0.5);
        --warning-glow: 0 0 20px rgba(255, 107, 107, 0.5);
    }

    /* ========================================
       🔤 GLOBAL TEXT VISIBILITY FIX
       ======================================== */
    * {
        color: inherit;
    }
    
    body, .stApp {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* Force all text to be white/visible */
    .stApp p, .stApp span, .stApp div, .stApp label,
    .stApp li, .stApp td, .stApp th, .stApp a {
        color: rgba(255, 255, 255, 0.9);
    }

    /* ========================================
       🌊 ANIMATED BACKGROUND
       ======================================== */
    .stApp {
        background: linear-gradient(135deg, #0a1628 0%, #1a2942 50%, #0d2137 100%);
        background-attachment: fixed;
    }
    
    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: 
            radial-gradient(ellipse at 20% 80%, rgba(0, 212, 255, 0.15) 0%, transparent 50%),
            radial-gradient(ellipse at 80% 20%, rgba(0, 255, 136, 0.1) 0%, transparent 50%),
            radial-gradient(ellipse at 50% 50%, rgba(0, 153, 204, 0.05) 0%, transparent 70%);
        pointer-events: none;
        z-index: 0;
        animation: nebulaPulse 8s ease-in-out infinite;
    }
    
    @keyframes nebulaPulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }

    /* ========================================
       ✨ GLASSMORPHISM CONTAINERS
       ======================================== */
    .stMarkdown, .stMetric, .element-container {
        position: relative;
        z-index: 1;
    }
    
    div[data-testid="stVerticalBlock"] > div {
        position: relative;
        z-index: 1;
    }

    /* Main content styling */
    .main .block-container {
        padding: 2rem 3rem;
        max-width: 1400px;
    }

    /* ========================================
       🎯 HOLOGRAPHIC CARDS
       ======================================== */
    .healthcare-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 
            0 8px 32px rgba(0, 0, 0, 0.3),
            inset 0 1px 0 rgba(255,255,255,0.1);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        position: relative;
        overflow: hidden;
    }
    
    .healthcare-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
        transition: left 0.5s;
    }
    
    .healthcare-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow: 
            0 20px 40px rgba(0, 212, 255, 0.2),
            0 0 60px rgba(0, 212, 255, 0.1),
            inset 0 1px 0 rgba(255,255,255,0.2);
        border-color: rgba(0, 212, 255, 0.5);
    }
    
    .healthcare-card:hover::before {
        left: 100%;
    }

    /* ========================================
       🔘 FUTURISTIC BUTTONS
       ======================================== */
    .stButton > button {
        background: linear-gradient(135deg, var(--vital-blue-start) 0%, var(--vital-blue-end) 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        letter-spacing: 0.5px;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) scale(1.05);
        box-shadow: 0 8px 25px rgba(0, 212, 255, 0.6);
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:active {
        transform: translateY(-1px) scale(1.02);
    }
    
    /* Primary button special styling */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #00FF88 0%, #00CC66 50%, #009944 100%);
        box-shadow: 0 4px 15px rgba(0, 255, 136, 0.4);
    }
    
    .stButton > button[kind="primary"]:hover {
        box-shadow: 0 8px 30px rgba(0, 255, 136, 0.6);
    }

    /* ========================================
       📊 METRIC CARDS - VITAL SIGNS
       ======================================== */
    div[data-testid="stMetric"] {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.15) 0%, rgba(0, 153, 204, 0.1) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(0, 212, 255, 0.3);
        border-radius: 16px;
        padding: 1.25rem;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    }
    
    div[data-testid="stMetric"]::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--vital-blue-start), var(--healing-green-start), var(--vital-blue-start));
        background-size: 200% 100%;
        animation: gradientFlow 3s linear infinite;
    }
    
    @keyframes gradientFlow {
        0% { background-position: 0% 50%; }
        100% { background-position: 200% 50%; }
    }
    
    div[data-testid="stMetric"]:hover {
        transform: translateY(-3px);
        box-shadow: var(--neon-glow);
        border-color: var(--vital-blue-start);
    }
    
    div[data-testid="stMetric"] label {
        color: rgba(255, 255, 255, 0.7) !important;
        font-size: 0.9rem !important;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
        color: white !important;
        font-size: 2rem !important;
        font-weight: 700;
        text-shadow: 0 0 20px rgba(0, 212, 255, 0.5);
    }

    /* ========================================
       📁 FILE UPLOADER - DATA INFUSION POD
       ======================================== */
    div[data-testid="stFileUploader"] {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 204, 0.05) 100%);
        border: 2px dashed rgba(0, 212, 255, 0.5);
        border-radius: 20px;
        padding: 2rem;
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }
    
    div[data-testid="stFileUploader"]::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0, 212, 255, 0.1) 0%, transparent 50%);
        transform: translate(-50%, -50%);
        animation: ripple 2s ease-out infinite;
        pointer-events: none;
    }
    
    @keyframes ripple {
        0% { transform: translate(-50%, -50%) scale(0.5); opacity: 1; }
        100% { transform: translate(-50%, -50%) scale(1); opacity: 0; }
    }
    
    div[data-testid="stFileUploader"]:hover {
        border-color: var(--vital-blue-start);
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.2) 0%, rgba(0, 153, 204, 0.1) 100%);
        box-shadow: var(--neon-glow);
    }
    
    div[data-testid="stFileUploader"] section {
        background: transparent !important;
    }
    
    div[data-testid="stFileUploader"] button {
        background: linear-gradient(135deg, var(--vital-blue-start), var(--vital-blue-end)) !important;
        border: none !important;
        border-radius: 10px !important;
    }

    /* ========================================
       📝 INPUT FIELDS - NEURAL INPUTS
       ======================================== */
    .stTextInput > div > div > input,
    .stSelectbox > div > div > div,
    .stTextArea > div > div > textarea {
        background: rgba(255, 255, 255, 0.05) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        border-radius: 12px !important;
        color: white !important;
        padding: 0.75rem 1rem !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > div:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--vital-blue-start) !important;
        box-shadow: 0 0 20px rgba(0, 212, 255, 0.3) !important;
        background: rgba(0, 212, 255, 0.1) !important;
    }
    
    .stTextInput > label,
    .stSelectbox > label,
    .stTextArea > label {
        color: rgba(255, 255, 255, 0.8) !important;
        font-weight: 500;
    }

    /* ========================================
       📋 EXPANDERS - NEURAL SYNAPSES
       ======================================== */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.15) 0%, rgba(0, 153, 204, 0.1) 100%) !important;
        border: 1px solid rgba(0, 212, 255, 0.3) !important;
        border-radius: 12px !important;
        color: white !important;
        transition: all 0.3s ease !important;
    }
    
    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.25) 0%, rgba(0, 153, 204, 0.2) 100%) !important;
        border-color: var(--vital-blue-start) !important;
        box-shadow: var(--neon-glow) !important;
    }
    
    .streamlit-expanderHeader p,
    .streamlit-expanderHeader span,
    div[data-testid="stExpander"] summary span,
    div[data-testid="stExpander"] summary p {
        color: white !important;
    }
    
    .streamlit-expanderContent {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-top: none !important;
        border-radius: 0 0 12px 12px !important;
    }
    
    .streamlit-expanderContent p,
    .streamlit-expanderContent span,
    .streamlit-expanderContent div {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* New Streamlit expander styling */
    div[data-testid="stExpander"] {
        border: 1px solid rgba(0, 212, 255, 0.3) !important;
        border-radius: 12px !important;
        background: rgba(0, 20, 40, 0.5) !important;
    }
    
    div[data-testid="stExpander"] summary {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.15), rgba(0, 153, 204, 0.1)) !important;
        border-radius: 12px 12px 0 0 !important;
        padding: 1rem !important;
    }
    
    div[data-testid="stExpander"] > div {
        background: transparent !important;
    }

    /* ========================================
       📊 DATAFRAMES - DATA MATRIX
       ======================================== */
    .stDataFrame {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(0, 212, 255, 0.3);
    }
    
    .stDataFrame > div {
        background: rgba(0, 0, 0, 0.3) !important;
    }
    
    div[data-testid="stDataFrame"] > div {
        background: linear-gradient(135deg, rgba(0, 20, 40, 0.9) 0%, rgba(0, 40, 60, 0.9) 100%);
        border-radius: 12px;
    }
    
    /* DataFrame text visibility */
    .stDataFrame th, .stDataFrame td,
    div[data-testid="stDataFrame"] th,
    div[data-testid="stDataFrame"] td,
    .stDataFrame span,
    div[data-testid="stDataFrame"] span {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* DataFrame header */
    .stDataFrame thead th,
    div[data-testid="stDataFrame"] thead th {
        background: rgba(0, 212, 255, 0.15) !important;
        color: #00D4FF !important;
        font-weight: 600 !important;
    }
    
    /* DataFrame rows */
    .stDataFrame tbody tr:hover,
    div[data-testid="stDataFrame"] tbody tr:hover {
        background: rgba(0, 212, 255, 0.1) !important;
    }

    /* ========================================
       ⚡ PROGRESS BARS - VITAL SIGNS
       ======================================== */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--vital-blue-start), var(--healing-green-start)) !important;
        border-radius: 10px !important;
        height: 12px !important;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.5);
        animation: pulseGlow 2s ease-in-out infinite;
    }
    
    @keyframes pulseGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 136, 0.5); }
        50% { box-shadow: 0 0 40px rgba(0, 255, 136, 0.8); }
    }
    
    .stProgress > div {
        background: rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }

    /* ========================================
       🏷️ ALERTS & MESSAGES
       ======================================== */
    .stAlert {
        border-radius: 12px !important;
        border: none !important;
        backdrop-filter: blur(10px);
    }
    
    div[data-testid="stAlert"][data-baseweb="notification"] {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.2), rgba(0, 153, 204, 0.1)) !important;
        border-left: 4px solid var(--vital-blue-start) !important;
    }
    
    .stSuccess {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.2), rgba(0, 204, 102, 0.1)) !important;
        border-left: 4px solid var(--healing-green-start) !important;
    }
    
    .stWarning {
        background: linear-gradient(135deg, rgba(255, 193, 7, 0.2), rgba(255, 152, 0, 0.1)) !important;
        border-left: 4px solid #FFC107 !important;
    }
    
    .stError {
        background: linear-gradient(135deg, rgba(255, 107, 107, 0.2), rgba(238, 90, 82, 0.1)) !important;
        border-left: 4px solid var(--pulse-red-start) !important;
    }

    /* ========================================
       🎨 TITLES & TYPOGRAPHY
       ======================================== */
    h1 {
        background: linear-gradient(135deg, var(--vital-blue-start), var(--healing-green-start));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800 !important;
        letter-spacing: -1px;
        text-shadow: none;
        animation: titleGlow 3s ease-in-out infinite alternate;
    }
    
    @keyframes titleGlow {
        0% { filter: drop-shadow(0 0 20px rgba(0, 212, 255, 0.5)); }
        100% { filter: drop-shadow(0 0 30px rgba(0, 255, 136, 0.5)); }
    }
    
    h2, h3, h4, h5, h6 {
        color: rgba(255, 255, 255, 0.95) !important;
        font-weight: 600;
    }
    
    p, span, div, label {
        color: rgba(255, 255, 255, 0.85);
    }
    
    /* Ensure all text in main content is visible */
    .main p, .main span, .main div, .main label {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* Markdown text */
    .stMarkdown p,
    .stMarkdown span,
    .stMarkdown li,
    .stMarkdown td,
    .stMarkdown th {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* Info, warning, error message text */
    .stAlert p, .stAlert span, .stAlert div {
        color: rgba(255, 255, 255, 0.95) !important;
    }
    
    /* Selectbox dropdown text */
    .stSelectbox div[data-baseweb="select"] span {
        color: white !important;
    }
    
    div[data-baseweb="popover"] li,
    div[data-baseweb="menu"] li,
    div[data-baseweb="select"] li {
        color: rgba(255, 255, 255, 0.9) !important;
        background: rgba(10, 22, 40, 0.98) !important;
    }
    
    div[data-baseweb="popover"] li:hover,
    div[data-baseweb="menu"] li:hover {
        background: rgba(0, 212, 255, 0.2) !important;
    }
    
    /* Toggle/Switch label text */
    .stToggle label span,
    div[data-testid="stToggle"] label span,
    div[data-testid="stCheckbox"] label span {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    /* Caption text */
    .stCaption, small, .caption {
        color: rgba(255, 255, 255, 0.7) !important;
    }

    /* ========================================
       🔲 SIDEBAR - COMMAND CENTER
       ======================================== */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(10, 22, 40, 0.98) 0%, rgba(26, 41, 66, 0.98) 100%) !important;
        border-right: 1px solid rgba(0, 212, 255, 0.2);
    }
    
    section[data-testid="stSidebar"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: linear-gradient(90deg, var(--vital-blue-start), var(--healing-green-start), var(--vital-blue-start));
        background-size: 200% 100%;
        animation: gradientFlow 3s linear infinite;
    }
    
    /* Sidebar ALL text elements */
    section[data-testid="stSidebar"] * {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] div {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    section[data-testid="stSidebar"] .stRadio > label,
    section[data-testid="stSidebar"] .stCheckbox > label {
        color: white !important;
    }
    
    /* Sidebar navigation links */
    section[data-testid="stSidebar"] a {
        color: rgba(255, 255, 255, 0.9) !important;
        text-decoration: none !important;
    }
    
    section[data-testid="stSidebar"] a:hover {
        color: #00D4FF !important;
    }
    
    /* Sidebar page links - nav items */
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a {
        color: rgba(255, 255, 255, 0.85) !important;
        padding: 0.75rem 1rem !important;
        border-radius: 10px !important;
        margin: 0.25rem 0.5rem !important;
        transition: all 0.3s ease !important;
        display: block !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover {
        background: rgba(0, 212, 255, 0.15) !important;
        color: #00D4FF !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] a[aria-current="page"],
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] li[class*="active"] a {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.25), rgba(0, 255, 136, 0.15)) !important;
        color: #00D4FF !important;
        border-left: 3px solid #00D4FF !important;
    }
    
    /* Sidebar nav list styling */
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] ul {
        padding: 0 !important;
        list-style: none !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] li {
        margin: 0.25rem 0 !important;
    }
    
    section[data-testid="stSidebar"] [data-testid="stSidebarNav"] span {
        color: rgba(255, 255, 255, 0.9) !important;
        font-weight: 500 !important;
    }
    
    /* Sidebar header/title */
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: white !important;
        background: none !important;
        -webkit-text-fill-color: white !important;
    }
    
    /* Sidebar selectbox and inputs */
    section[data-testid="stSidebar"] .stSelectbox label,
    section[data-testid="stSidebar"] .stTextInput label,
    section[data-testid="stSidebar"] .stNumberInput label {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    section[data-testid="stSidebar"] .stSelectbox > div > div,
    section[data-testid="stSidebar"] .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.1) !important;
        border: 1px solid rgba(255, 255, 255, 0.2) !important;
        color: white !important;
    }
    
    /* Sidebar buttons */
    section[data-testid="stSidebar"] .stButton > button {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.3), rgba(0, 153, 204, 0.2)) !important;
        border: 1px solid rgba(0, 212, 255, 0.4) !important;
        color: white !important;
    }
    
    section[data-testid="stSidebar"] .stButton > button:hover {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.5), rgba(0, 153, 204, 0.4)) !important;
        border-color: #00D4FF !important;
    }

    /* ========================================
       📑 TABS - NEURAL PATHWAYS
       ======================================== */
    .stTabs [data-baseweb="tab-list"] {
        background: rgba(0, 0, 0, 0.2);
        border-radius: 12px;
        padding: 0.5rem;
        gap: 0.5rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 8px;
        color: rgba(255, 255, 255, 0.7);
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(0, 212, 255, 0.2);
        color: white;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--vital-blue-start), var(--vital-blue-end)) !important;
        color: white !important;
    }

    /* ========================================
       ✅ CHECKBOXES - NEURAL SWITCHES
       ======================================== */
    .stCheckbox > label > div[data-testid="stCheckbox"] > div {
        background: rgba(0, 212, 255, 0.2) !important;
        border-color: rgba(0, 212, 255, 0.5) !important;
        border-radius: 6px !important;
    }
    
    .stCheckbox > label > div[data-testid="stCheckbox"] > div:checked {
        background: linear-gradient(135deg, var(--vital-blue-start), var(--healing-green-start)) !important;
    }

    /* ========================================
       🎭 SPECIAL STATUS BADGES
       ======================================== */
    .status-validated {
        background: linear-gradient(135deg, var(--healing-green-start), var(--healing-green-end));
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        box-shadow: 0 2px 10px rgba(0, 255, 136, 0.4);
        animation: successPulse 2s ease-in-out infinite;
    }
    
    @keyframes successPulse {
        0%, 100% { box-shadow: 0 2px 10px rgba(0, 255, 136, 0.4); }
        50% { box-shadow: 0 2px 20px rgba(0, 255, 136, 0.7); }
    }
    
    .status-pending {
        background: linear-gradient(135deg, #FFB347, #FF8C00);
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        box-shadow: 0 2px 10px rgba(255, 179, 71, 0.4);
    }
    
    .status-qa-required {
        background: linear-gradient(135deg, var(--pulse-red-start), var(--pulse-red-end));
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        box-shadow: 0 2px 10px rgba(255, 107, 107, 0.4);
        animation: warningPulse 1.5s ease-in-out infinite;
    }
    
    @keyframes warningPulse {
        0%, 100% { box-shadow: 0 2px 10px rgba(255, 107, 107, 0.4); }
        50% { box-shadow: 0 2px 20px rgba(255, 107, 107, 0.8); }
    }
    
    .status-processing {
        background: linear-gradient(135deg, var(--vital-blue-start), var(--vital-blue-end));
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        box-shadow: 0 2px 10px rgba(0, 212, 255, 0.4);
        animation: processingPulse 1s ease-in-out infinite;
    }
    
    @keyframes processingPulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }

    /* ========================================
       🌟 FLOATING PARTICLES
       ======================================== */
    .particles-bg {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: 0;
        overflow: hidden;
    }
    
    .particle {
        position: absolute;
        width: 4px;
        height: 4px;
        background: rgba(0, 212, 255, 0.6);
        border-radius: 50%;
        animation: float 15s infinite ease-in-out;
    }
    
    @keyframes float {
        0%, 100% { transform: translateY(100vh) rotate(0deg); opacity: 0; }
        10% { opacity: 1; }
        90% { opacity: 1; }
        100% { transform: translateY(-100vh) rotate(720deg); opacity: 0; }
    }

    /* ========================================
       📱 RESPONSIVE ADJUSTMENTS
       ======================================== */
    @media (max-width: 768px) {
        .main .block-container {
            padding: 1rem;
        }
        
        div[data-testid="stMetric"] {
            padding: 1rem;
        }
        
        div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
            font-size: 1.5rem !important;
        }
    }

    /* ========================================
       🎬 PAGE TRANSITIONS
       ======================================== */
    .main {
        animation: fadeInUp 0.5s ease-out;
    }
    
    @keyframes fadeInUp {
        0% { opacity: 0; transform: translateY(20px); }
        100% { opacity: 1; transform: translateY(0); }
    }

    /* ========================================
       💫 DOWNLOAD BUTTON SPECIAL
       ======================================== */
    .stDownloadButton > button {
        background: linear-gradient(135deg, #9333EA, #7C3AED, #6366F1) !important;
        border: none !important;
        box-shadow: 0 4px 15px rgba(147, 51, 234, 0.4) !important;
    }
    
    .stDownloadButton > button:hover {
        box-shadow: 0 8px 30px rgba(147, 51, 234, 0.6) !important;
        transform: translateY(-3px) scale(1.05);
    }

    /* ========================================
       🔄 SPINNER ENHANCEMENT
       ======================================== */
    .stSpinner > div {
        border-color: var(--vital-blue-start) !important;
    }
    
    /* Hide default Streamlit branding for cleaner look */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    </style>
    """


def get_animated_background():
    """Returns HTML for animated particle background"""
    return """
    <div class="particles-bg">
        <div class="particle" style="left: 10%; animation-delay: 0s;"></div>
        <div class="particle" style="left: 20%; animation-delay: 2s;"></div>
        <div class="particle" style="left: 30%; animation-delay: 4s;"></div>
        <div class="particle" style="left: 40%; animation-delay: 1s;"></div>
        <div class="particle" style="left: 50%; animation-delay: 3s;"></div>
        <div class="particle" style="left: 60%; animation-delay: 5s;"></div>
        <div class="particle" style="left: 70%; animation-delay: 2.5s;"></div>
        <div class="particle" style="left: 80%; animation-delay: 4.5s;"></div>
        <div class="particle" style="left: 90%; animation-delay: 1.5s;"></div>
    </div>
    """


def get_vital_core_animation():
    """Returns CSS for the central vital core orb animation - CSS only, no parameters"""
    return """
    <style>
    .vital-core-container {
        display: flex;
        justify-content: center;
        align-items: center;
        margin: 2rem 0;
        position: relative;
    }
    
    .vital-orb {
        width: 180px;
        height: 180px;
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        box-shadow: 
            0 0 60px rgba(0, 212, 255, 0.5),
            0 0 100px rgba(0, 212, 255, 0.3),
            inset 0 0 60px rgba(255,255,255,0.1);
        animation: vitalPulse 2s ease-in-out infinite;
        position: relative;
        z-index: 2;
    }
    
    .vital-pulse {
        position: absolute;
        width: 100%;
        height: 100%;
        border-radius: 50%;
        background: inherit;
        animation: pulseRing 2s ease-out infinite;
        z-index: 1;
    }
    
    .orb-content {
        text-align: center;
        color: white;
        text-shadow: 0 2px 10px rgba(0,0,0,0.3);
        z-index: 3;
    }
    
    .orb-percentage {
        font-size: 2.5rem;
        font-weight: 800;
    }
    
    .orb-label {
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        opacity: 0.9;
    }
    
    .orbital-ring {
        position: absolute;
        width: 220px;
        height: 220px;
        border-radius: 50%;
        border: 2px solid rgba(0, 212, 255, 0.3);
        animation: orbitRing 8s linear infinite;
    }
    
    @keyframes vitalPulse {
        0%, 100% { 
            transform: scale(1); 
            box-shadow: 0 0 60px rgba(0, 212, 255, 0.5), 0 0 100px rgba(0, 212, 255, 0.3);
        }
        50% { 
            transform: scale(1.03); 
            box-shadow: 0 0 80px rgba(0, 212, 255, 0.7), 0 0 120px rgba(0, 212, 255, 0.4);
        }
    }
    
    @keyframes pulseRing {
        0% { transform: scale(1); opacity: 1; }
        100% { transform: scale(1.5); opacity: 0; }
    }
    
    @keyframes orbitRing {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    </style>
    """


def get_heartbeat_progress():
    """Returns CSS for heartbeat-style progress bar - CSS only"""
    return """
    <style>
    .heartbeat-container {
        width: 100%;
        height: 10px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        overflow: hidden;
        position: relative;
    }
    
    .heartbeat-bar {
        height: 100%;
        background: linear-gradient(90deg, #00D4FF, #00FF88);
        border-radius: 10px;
        box-shadow: 0 0 20px rgba(0, 255, 136, 0.6);
        animation: progressGlow 2s ease-in-out infinite;
        transition: width 0.5s ease;
    }
    
    .heartbeat-pulse {
        position: absolute;
        top: 50%;
        right: 0;
        transform: translateY(-50%);
        width: 6px;
        height: 16px;
        background: white;
        border-radius: 3px;
        box-shadow: 0 0 10px white;
        animation: heartbeat 1s ease-in-out infinite;
    }
    
    @keyframes progressGlow {
        0%, 100% { box-shadow: 0 0 20px rgba(0, 255, 136, 0.6); }
        50% { box-shadow: 0 0 40px rgba(0, 255, 136, 0.9); }
    }
    
    @keyframes heartbeat {
        0%, 100% { transform: translateY(-50%) scaleY(1); }
        50% { transform: translateY(-50%) scaleY(1.3); }
    }
    </style>
    """


def get_holographic_card():
    """Returns CSS for holographic floating cards - CSS only"""
    return """
    <style>
    .holographic-card {
        background: linear-gradient(135deg, rgba(147, 51, 234, 0.15), rgba(99, 102, 241, 0.1));
        backdrop-filter: blur(20px);
        border: 1px solid rgba(147, 51, 234, 0.3);
        border-radius: 20px;
        padding: 1.5rem;
        margin: 1rem 0;
        position: relative;
        overflow: hidden;
    }
    
    .holographic-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 200%;
        height: 100%;
        background: linear-gradient(
            90deg,
            transparent,
            rgba(255, 255, 255, 0.1),
            transparent
        );
        animation: holographicShine 3s ease-in-out infinite;
    }
    
    @keyframes holographicShine {
        0% { left: -100%; }
        50%, 100% { left: 100%; }
    }
    </style>
    """


def get_metric_card(label, value, icon="📊", color="#00D4FF"):
    """Returns HTML for an enhanced metric card with custom color"""
    return f"""
    <div style="
        background: linear-gradient(135deg, {color}22, {color}11);
        backdrop-filter: blur(10px);
        border: 1px solid {color}55;
        border-radius: 16px;
        padding: 1.25rem;
        text-align: center;
        transition: all 0.3s ease;
        position: relative;
        overflow: hidden;
    ">
        <div style="font-size: 1.75rem; margin-bottom: 0.5rem;">{icon}</div>
        <div style="
            font-size: 2rem;
            font-weight: 800;
            color: {color};
        ">{value}</div>
        <div style="
            color: rgba(255,255,255,0.7);
            font-size: 0.8rem;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-top: 0.25rem;
        ">{label}</div>
        <div style="
            position: absolute;
            bottom: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, transparent, {color}, transparent);
        "></div>
    </div>
    """


def get_upload_zone_styles():
    """Additional styles specific to upload page"""
    return """
    <style>
    .upload-zone {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1) 0%, rgba(0, 153, 204, 0.05) 100%);
        border: 2px dashed rgba(0, 212, 255, 0.5);
        border-radius: 24px;
        padding: 3rem;
        text-align: center;
        transition: all 0.4s ease;
        position: relative;
        overflow: hidden;
    }
    
    .upload-zone:hover {
        border-color: #00D4FF;
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.2) 0%, rgba(0, 153, 204, 0.1) 100%);
        box-shadow: 0 0 40px rgba(0, 212, 255, 0.3);
    }
    
    .upload-icon {
        font-size: 4rem;
        animation: floatUpDown 3s ease-in-out infinite;
    }
    
    @keyframes floatUpDown {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-10px); }
    }
    
    .data-preview-card {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.1) 0%, rgba(0, 204, 102, 0.05) 100%);
        border: 1px solid rgba(0, 255, 136, 0.3);
        border-radius: 16px;
        padding: 1.5rem;
        margin-top: 1rem;
    }
    </style>
    """
