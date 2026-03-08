"""
Multi-language translation module for AgriLend AI.
Supports: English (en), Hindi (hi), Tamil (ta), Telugu (te)
"""

import streamlit as st

LANGUAGES = {
    "en": "English",
    "hi": "हिन्दी (Hindi)",
    "ta": "தமிழ் (Tamil)",
    "te": "తెలుగు (Telugu)",
}

TRANSLATIONS = {
    # ── App-level ──
    "logout": {"en": "🚪 Logout", "hi": "🚪 लॉगआउट", "ta": "🚪 வெளியேறு"},

    # ── Home Page ──
    "home_features": {"en": "Features", "hi": "विशेषताएं", "ta": "அம்சங்கள்"},
    "home_how_it_works": {"en": "How It Works", "hi": "यह कैसे काम करता है", "ta": "இது எப்படி வேலை செய்கிறது"},
    "home_about": {"en": "About", "hi": "हमारे बारे में", "ta": "எங்களைப் பற்றி"},
    "home_badge": {"en": "&#128640; AI-Powered Platform", "hi": "&#128640; AI-संचालित प्लेटफॉर्म", "ta": "&#128640; AI-இயங்கும் தளம்"},
    "home_hero_title": {
        "en": "Smarter Agri Loans,<br><span>Powered by AI</span>",
        "hi": "स्मार्ट कृषि ऋण,<br><span>AI द्वारा संचालित</span>",
        "ta": "புத்திசாலி விவசாயக் கடன்கள்,<br><span>AI மூலம் இயங்குகிறது</span>",
    },
    "home_hero_desc": {
        "en": "Empowering farmers with transparent credit access and lenders with intelligent risk analytics &mdash; using machine learning, real-time weather, commodity prices &amp; automated document verification.",
        "hi": "किसानों को पारदर्शी ऋण पहुँच और ऋणदाताओं को बुद्धिमान जोखिम विश्लेषण प्रदान करना &mdash; मशीन लर्निंग, रीयल-टाइम मौसम, कमोडिटी मूल्य और स्वचालित दस्तावेज़ सत्यापन।",
        "ta": "விவசாயிகளுக்கு வெளிப்படையான கடன் அணுகலும் கடன் வழங்குநர்களுக்கு புத்திசாலி இடர் பகுப்பாய்வும் &mdash; இயந்திர கற்றல், நிகழ்நேர வானிலை, பொருள் விலைகள் மற்றும் தானியங்கி ஆவண சரிபார்ப்பு.",
    },
    "home_risk_scoring": {"en": "Intelligent Risk Scoring", "hi": "बुद्धिमान जोखिम स्कोरिंग", "ta": "புத்திசாலி இடர் மதிப்பீடு"},
    "home_risk_desc": {
        "en": "ML model analyzes 5+ factors to predict loan default probability with high accuracy",
        "hi": "ML मॉडल 5+ कारकों का विश्लेषण करता है",
        "ta": "ML மாதிரி 5+ காரணிகளை பகுப்பாய்வு செய்கிறது",
    },
    "home_accuracy": {"en": "Accuracy", "hi": "सटीकता", "ta": "துல்லியம்"},
    "home_farmers": {"en": "Farmers", "hi": "किसान", "ta": "விவசாயிகள்"},
    "home_processed": {"en": "Processed", "hi": "संसाधित", "ta": "செயலாக்கப்பட்டது"},
    "home_get_started": {"en": "Get Started - It's Free", "hi": "शुरू करें - यह मुफ्त है", "ta": "தொடங்குங்கள் - இது இலவசம்"},
    "home_everything_you_need": {"en": "Everything You Need", "hi": "आपको जो कुछ भी चाहिए", "ta": "உங்களுக்கு தேவையான அனைத்தும்"},
    "home_everything_desc": {
        "en": "A comprehensive platform for agricultural lending powered by cutting-edge AI",
        "hi": "अत्याधुनिक AI द्वारा संचालित कृषि ऋण के लिए एक व्यापक मंच",
        "ta": "நவீன AI மூலம் இயங்கும் விவசாயக் கடன் வழங்குதலுக்கான விரிவான தளம்",
    },
    "home_ai_risk": {"en": "AI Risk Prediction", "hi": "AI जोखिम भविष्यवाणी", "ta": "AI இடர் கணிப்பு"},
    "home_ai_risk_desc": {
        "en": "Random Forest model predicts default risk at 30, 60 &amp; 90-day horizons using multi-factor analysis",
        "hi": "रैंडम फ़ॉरेस्ट मॉडल 30, 60 और 90 दिनों के लिए बहु-कारक विश्लेषण द्वारा डिफ़ॉल्ट जोखिम की भविष्यवाणी करता है",
        "ta": "ரேண்டம் ஃபாரஸ்ட் மாதிரி 30, 60 மற்றும் 90 நாட்களுக்கான இயல்புநிலை இடரை பல-காரணி பகுப்பாய்வு மூலம் கணிக்கிறது",
    },
    "home_weather": {"en": "Weather Intelligence", "hi": "मौसम बुद्धिमत्ता", "ta": "வானிலை நுண்ணறிவு"},
    "home_weather_desc": {
        "en": "Real-time OpenWeatherMap integration with drought &amp; flood risk assessment for every district",
        "hi": "हर जिले के लिए सूखा और बाढ़ जोखिम मूल्यांकन के साथ रीयल-टाइम OpenWeatherMap एकीकरण",
        "ta": "ஒவ்வொரு மாவட்டத்திற்கும் வறட்சி மற்றும் வெள்ள இடர் மதிப்பீட்டுடன் நிகழ்நேர OpenWeatherMap ஒருங்கிணைப்பு",
    },
    "home_commodity": {"en": "Commodity Tracking", "hi": "कमोडिटी ट्रैकिंग", "ta": "பொருள் கண்காணிப்பு"},
    "home_commodity_desc": {
        "en": "Live market prices vs. MSP benchmarks with trend analysis and price volatility signals",
        "hi": "ट्रेंड विश्लेषण और मूल्य अस्थिरता संकेतों के साथ लाइव बाजार मूल्य बनाम MSP बेंचमार्क",
        "ta": "போக்கு பகுப்பாய்வு மற்றும் விலை ஏற்ற இறக்க சமிக்ஞைகளுடன் நேரடி சந்தை விலைகள் எதிர் MSP அளவுகோல்கள்",
    },
    "home_news": {"en": "News Sentiment", "hi": "समाचार भावना", "ta": "செய்தி மனநிலை"},
    "home_news_desc": {
        "en": "AI-driven sentiment analysis of agriculture news to gauge sector outlook and risks",
        "hi": "क्षेत्र दृष्टिकोण और जोखिमों का आकलन करने के लिए कृषि समाचारों का AI-संचालित भावना विश्लेषण",
        "ta": "துறை கண்ணோட்டம் மற்றும் இடர்களை மதிப்பிட விவசாய செய்திகளின் AI-இயக்கப்படும் மனநிலை பகுப்பாய்வு",
    },
    "home_digilocker": {"en": "DigiLocker Verified", "hi": "DigiLocker सत्यापित", "ta": "DigiLocker சரிபார்க்கப்பட்டது"},
    "home_digilocker_desc": {
        "en": "Automated document verification with SHA-256 hash-based tamper detection and issuer checks",
        "hi": "SHA-256 हैश-आधारित छेड़छाड़ पहचान और जारीकर्ता जांच के साथ स्वचालित दस्तावेज़ सत्यापन",
        "ta": "SHA-256 ஹாஷ் அடிப்படையிலான சேதம் கண்டறிதல் மற்றும் வழங்குநர் சரிபார்ப்புடன் தானியங்கி ஆவண சரிபார்ப்பு",
    },
    "home_assistant": {"en": "Smart Assistant", "hi": "स्मार्ट सहायक", "ta": "ஸ்மார்ட் உதவியாளர்"},
    "home_assistant_desc": {
        "en": "Built-in AI chatbot helps farmers understand eligibility, track applications, and get guidance",
        "hi": "इन-बिल्ट AI चैटबॉट किसानों को पात्रता समझने, आवेदन ट्रैक करने में मदद करता है",
        "ta": "உள்ளமைக்கப்பட்ட AI சாட்போட் விவசாயிகளுக்கு தகுதி, விண்ணப்பங்களை கண்காணிக்க உதவுகிறது",
    },
    "home_how_title": {"en": "How It Works", "hi": "यह कैसे काम करता है", "ta": "இது எப்படி வேலை செய்கிறது"},
    "home_how_desc": {
        "en": "From registration to disbursement in five simple steps",
        "hi": "पंजीकरण से वितरण तक पाँच सरल चरणों में",
        "ta": "பதிவிலிருந்து வழங்குதல் வரை ஐந்து எளிய படிகளில்",
    },
    "home_step_register": {"en": "Register", "hi": "पंजीकरण", "ta": "பதிவு"},
    "home_step_register_desc": {"en": "Create farmer or lender account", "hi": "किसान या ऋणदाता खाता बनाएं", "ta": "விவசாயி அல்லது கடன் வழங்குநர் கணக்கை உருவாக்கவும்"},
    "home_step_upload": {"en": "Upload Docs", "hi": "दस्तावेज़ अपलोड करें", "ta": "ஆவணங்களை பதிவேற்றவும்"},
    "home_step_upload_desc": {"en": "Aadhaar, land records, bank statement", "hi": "आधार, भूमि रिकॉर्ड, बैंक स्टेटमेंट", "ta": "ஆதார், நில பதிவுகள், வங்கி அறிக்கை"},
    "home_step_ai": {"en": "AI Analysis", "hi": "AI विश्लेषण", "ta": "AI பகுப்பாய்வு"},
    "home_step_ai_desc": {"en": "ML + weather + market data scoring", "hi": "ML + मौसम + बाजार डेटा स्कोरिंग", "ta": "ML + வானிலை + சந்தை தரவு மதிப்பீடு"},
    "home_step_risk": {"en": "Risk Report", "hi": "जोखिम रिपोर्ट", "ta": "இடர் அறிக்கை"},
    "home_step_risk_desc": {"en": "Get score &amp; loan recommendation", "hi": "स्कोर और ऋण सिफारिश प्राप्त करें", "ta": "மதிப்பெண் மற்றும் கடன் பரிந்துரையைப் பெறவும்"},
    "home_step_funded": {"en": "Get Funded", "hi": "ऋण प्राप्त करें", "ta": "நிதி பெறுங்கள்"},
    "home_step_funded_desc": {"en": "Lender reviews &amp; approves loan", "hi": "ऋणदाता समीक्षा और ऋण स्वीकृत करता है", "ta": "கடன் வழங்குநர் மதிப்பாய்வு செய்து கடனை அங்கீகரிக்கிறார்"},
    "home_built_for": {"en": "Built For", "hi": "किसके लिए बनाया गया", "ta": "யாருக்காக உருவாக்கப்பட்டது"},
    "home_built_desc": {
        "en": "Bridging the gap between farmers and lenders with transparent AI",
        "hi": "पारदर्शी AI के साथ किसानों और ऋणदाताओं के बीच की खाई को पाटना",
        "ta": "வெளிப்படையான AI மூலம் விவசாயிகளுக்கும் கடன் வழங்குநர்களுக்கும் இடையிலான இடைவெளியை குறைத்தல்",
    },
    "home_for_farmers": {"en": "For Farmers", "hi": "किसानों के लिए", "ta": "விவசாயிகளுக்கு"},
    "home_farmer_f1": {"en": "Simple one-page loan application", "hi": "सरल एक-पृष्ठ ऋण आवेदन", "ta": "எளிய ஒரு பக்க கடன் விண்ணப்பம்"},
    "home_farmer_f2": {"en": "Instant DigiLocker document verification", "hi": "तत्काल DigiLocker दस्तावेज़ सत्यापन", "ta": "உடனடி DigiLocker ஆவண சரிபார்ப்பு"},
    "home_farmer_f3": {"en": "Real-time application tracking", "hi": "रीयल-टाइम आवेदन ट्रैकिंग", "ta": "நிகழ்நேர விண்ணப்ப கண்காணிப்பு"},
    "home_farmer_f4": {"en": "AI chatbot for eligibility guidance", "hi": "पात्रता मार्गदर्शन के लिए AI चैटबॉट", "ta": "தகுதி வழிகாட்டுதலுக்கான AI சாட்போட்"},
    "home_farmer_f5": {"en": "Transparent risk assessment", "hi": "पारदर्शी जोखिम मूल्यांकन", "ta": "வெளிப்படையான இடர் மதிப்பீடு"},
    "home_for_lenders": {"en": "For Lenders", "hi": "ऋणदाताओं के लिए", "ta": "கடன் வழங்குநர்களுக்கு"},
    "home_lender_f1": {"en": "AI-powered borrower risk scoring", "hi": "AI-संचालित उधारकर्ता जोखिम स्कोरिंग", "ta": "AI-இயக்கப்படும் கடன் வாங்குபவர் இடர் மதிப்பீடு"},
    "home_lender_f2": {"en": "Weather &amp; market-aware decisions", "hi": "मौसम और बाजार-जागरूक निर्णय", "ta": "வானிலை மற்றும் சந்தை-அறிவு முடிவுகள்"},
    "home_lender_f3": {"en": "Portfolio monitoring dashboard", "hi": "पोर्टफोलियो निगरानी डैशबोर्ड", "ta": "போர்ட்ஃபோலியோ கண்காணிப்பு டாஷ்போர்டு"},
    "home_lender_f4": {"en": "Automated document verification", "hi": "स्वचालित दस्तावेज़ सत्यापन", "ta": "தானியங்கி ஆவண சரிபார்ப்பு"},
    "home_lender_f5": {"en": "Loan approval &amp; rejection workflow", "hi": "ऋण अनुमोदन और अस्वीकृति कार्यप्रवाह", "ta": "கடன் ஒப்புதல் மற்றும் நிராகரிப்பு பணிப்பாய்வு"},
    "home_cta_title": {
        "en": "Ready to Transform Agricultural Lending?",
        "hi": "कृषि ऋण को बदलने के लिए तैयार हैं?",
        "ta": "விவசாயக் கடன் வழங்குதலை மாற்ற தயாரா?",
    },
    "home_cta_desc": {
        "en": "Join thousands of farmers and lenders already using AgriLend AI",
        "hi": "हजारों किसान और ऋणदाता पहले से AgriLend AI का उपयोग कर रहे हैं",
        "ta": "ஏற்கனவே AgriLend AI பயன்படுத்தும் ஆயிரக்கணக்கான விவசாயிகள் மற்றும் கடன் வழங்குநர்களுடன் இணையுங்கள்",
    },
    "home_login_register": {"en": "Login / Register Now", "hi": "लॉगिन / रजिस्टर करें", "ta": "உள்நுழைக / பதிவு செய்யுங்கள்"},

    # ── Auth Page ──
    "auth_subtitle": {
        "en": "AI-Powered Agricultural Credit Risk Monitoring",
        "hi": "AI-संचालित कृषि ऋण जोखिम निगरानी",
        "ta": "AI-இயங்கும் விவசாய கடன் இடர் கண்காணிப்பு",
    },
    "auth_back_home": {"en": "← Back to Home", "hi": "← होम पर वापस जाएं", "ta": "← முகப்புக்குத் திரும்பு"},
    "auth_farmer_tab": {"en": "🧑‍🌾  Farmer", "hi": "🧑‍🌾  किसान", "ta": "🧑‍🌾  விவசாயி"},
    "auth_lender_tab": {"en": "🏦  Lender", "hi": "🏦  ऋणदाता", "ta": "🏦  கடன் வழங்குநர்"},
    "auth_login": {"en": "🔑 Login", "hi": "🔑 लॉगिन", "ta": "🔑 உள்நுழைவு"},
    "auth_register": {"en": "📝 Register", "hi": "📝 रजिस्टर", "ta": "📝 பதிவு"},
    "auth_farmer_login": {"en": "Farmer Login", "hi": "किसान लॉगिन", "ta": "விவசாயி உள்நுழைவு"},
    "auth_lender_login": {"en": "Lender Login", "hi": "ऋणदाता लॉगिन", "ta": "கடன் வழங்குநர் உள்நுழைவு"},
    "auth_enter_creds": {
        "en": "Enter your credentials to access the {role} portal",
        "hi": "{role} पोर्टल तक पहुँचने के लिए अपनी जानकारी दर्ज करें",
        "ta": "{role} போர்ட்டலை அணுக உங்கள் சான்றுகளை உள்ளிடவும்",
    },
    "auth_username": {"en": "Username", "hi": "उपयोगकर्ता नाम", "ta": "பயனர் பெயர்"},
    "auth_password": {"en": "Password", "hi": "पासवर्ड", "ta": "கடவுச்சொல்"},
    "auth_sign_in": {"en": "Sign In as {label}", "hi": "{label} के रूप में साइन इन करें", "ta": "{label} ஆக உள்நுழையவும்"},
    "auth_create_account": {"en": "Create {label} Account", "hi": "{label} खाता बनाएं", "ta": "{label} கணக்கை உருவாக்கவும்"},
    "auth_fill_details": {"en": "Fill in your details to register", "hi": "पंजीकरण के लिए अपनी जानकारी भरें", "ta": "பதிவு செய்ய உங்கள் விவரங்களை நிரப்பவும்"},
    "auth_choose_username": {"en": "Choose Username", "hi": "उपयोगकर्ता नाम चुनें", "ta": "பயனர் பெயரைத் தேர்ந்தெடுக்கவும்"},
    "auth_full_name": {"en": "Full Name", "hi": "पूरा नाम", "ta": "முழு பெயர்"},
    "auth_confirm_password": {"en": "Confirm Password", "hi": "पासवर्ड की पुष्टि करें", "ta": "கடவுச்சொல்லை உறுதிப்படுத்தவும்"},
    "auth_phone": {"en": "Phone Number", "hi": "फोन नंबर", "ta": "தொலைபேசி எண்"},
    "auth_state": {"en": "State", "hi": "राज्य", "ta": "மாநிலம்"},
    "auth_district": {"en": "District", "hi": "जिला", "ta": "மாவட்டம்"},
    "auth_branch": {"en": "Branch / Organization", "hi": "शाखा / संगठन", "ta": "கிளை / நிறுவனம்"},
    "auth_designation": {"en": "Designation", "hi": "पदनाम", "ta": "பதவி"},
    "auth_demo_title": {"en": "🔑 Quick Demo Access", "hi": "🔑 त्वरित डेमो एक्सेस", "ta": "🔑 விரைவு டெமோ அணுகல்"},
    "auth_fill_required": {"en": "Please fill in all required fields.", "hi": "कृपया सभी आवश्यक फ़ील्ड भरें।", "ta": "தயவுசெய்து அனைத்து தேவையான புலங்களையும் நிரப்பவும்."},
    "auth_enter_both": {"en": "Please enter both username and password.", "hi": "कृपया उपयोगकर्ता नाम और पासवर्ड दोनों दर्ज करें।", "ta": "தயவுசெய்து பயனர் பெயர் மற்றும் கடவுச்சொல் இரண்டையும் உள்ளிடவும்."},
    "auth_invalid": {"en": "❌ Invalid username or password.", "hi": "❌ अमान्य उपयोगकर्ता नाम या पासवर्ड।", "ta": "❌ தவறான பயனர் பெயர் அல்லது கடவுச்சொல்."},
    "auth_pass_mismatch": {"en": "Passwords do not match.", "hi": "पासवर्ड मेल नहीं खाते।", "ta": "கடவுச்சொற்கள் பொருந்தவில்லை."},

    # ── Farmer Page ──
    "farmer_welcome": {"en": "Welcome, {name}", "hi": "स्वागत है, {name}", "ta": "வரவேற்கிறோம், {name}"},
    "farmer_nav_new": {"en": "📝 New Application", "hi": "📝 नया आवेदन", "ta": "📝 புதிய விண்ணப்பம்"},
    "farmer_nav_my": {"en": "📂 My Applications", "hi": "📂 मेरे आवेदन", "ta": "📂 எனது விண்ணப்பங்கள்"},
    "farmer_portal_title": {"en": "🧑‍🌾 Farmer Loan Application Portal", "hi": "🧑‍🌾 किसान ऋण आवेदन पोर्टल", "ta": "🧑‍🌾 விவசாயி கடன் விண்ணப்ப போர்ட்டல்"},
    "farmer_portal_desc": {
        "en": "Upload documents, fill your details, and submit loan applications",
        "hi": "दस्तावेज़ अपलोड करें, अपना विवरण भरें, और ऋण आवेदन जमा करें",
        "ta": "ஆவணங்களை பதிவேற்றவும், உங்கள் விவரங்களை நிரப்பவும், கடன் விண்ணப்பங்களை சமர்ப்பிக்கவும்",
    },
    "farmer_step1": {"en": "📄 Step 1 — Upload & Verify Documents", "hi": "📄 चरण 1 — दस्तावेज़ अपलोड और सत्यापित करें", "ta": "📄 படி 1 — ஆவணங்களை பதிவேற்றி சரிபார்க்கவும்"},
    "farmer_doc_desc": {
        "en": "Documents are verified automatically via **DigiLocker** integration.",
        "hi": "दस्तावेज़ **DigiLocker** एकीकरण द्वारा स्वचालित रूप से सत्यापित होते हैं।",
        "ta": "ஆவணங்கள் **DigiLocker** ஒருங்கிணைப்பு மூலம் தானாகவே சரிபார்க்கப்படுகின்றன.",
    },
    "farmer_doc_progress": {
        "en": "Documents: {verified} / {total} verified",
        "hi": "दस्तावेज़: {verified} / {total} सत्यापित",
        "ta": "ஆவணங்கள்: {verified} / {total} சரிபார்க்கப்பட்டது",
    },
    "farmer_all_verified": {
        "en": "✅ All documents verified! Proceed to fill your details.",
        "hi": "✅ सभी दस्तावेज़ सत्यापित! अपना विवरण भरने के लिए आगे बढ़ें।",
        "ta": "✅ அனைத்து ஆவணங்களும் சரிபார்க்கப்பட்டன! உங்கள் விவரங்களை நிரப்ப தொடரவும்.",
    },
    "farmer_pending": {"en": "⏳ Pending: {docs}", "hi": "⏳ लंबित: {docs}", "ta": "⏳ நிலுவையில்: {docs}"},
    "farmer_step2": {"en": "📋 Step 2 — Farmer & Crop Details", "hi": "📋 चरण 2 — किसान और फसल विवरण", "ta": "📋 படி 2 — விவசாயி மற்றும் பயிர் விவரங்கள்"},
    "farmer_personal": {"en": "👤 Personal Information", "hi": "👤 व्यक्तिगत जानकारी", "ta": "👤 தனிப்பட்ட தகவல்"},
    "farmer_crop_details": {"en": "🌱 Crop & Loan Details", "hi": "🌱 फसल और ऋण विवरण", "ta": "🌱 பயிர் மற்றும் கடன் விவரங்கள்"},
    "farmer_full_name": {"en": "Full Name", "hi": "पूरा नाम", "ta": "முழு பெயர்"},
    "farmer_phone": {"en": "Phone Number", "hi": "फोन नंबर", "ta": "தொலைபேசி எண்"},
    "farmer_state": {"en": "State", "hi": "राज्य", "ta": "மாநிலம்"},
    "farmer_district": {"en": "District", "hi": "जिला", "ta": "மாவட்டம்"},
    "farmer_crop": {"en": "Crop", "hi": "फसल", "ta": "பயிர்"},
    "farmer_land": {"en": "Land Size (acres)", "hi": "भूमि का आकार (एकड़)", "ta": "நிலத்தின் அளவு (ஏக்கர்)"},
    "farmer_production": {"en": "Expected Production (tonnes)", "hi": "अपेक्षित उत्पादन (टन)", "ta": "எதிர்பார்க்கப்படும் உற்பத்தி (டன்)"},
    "farmer_price": {"en": "Market Price (₹/quintal)", "hi": "बाजार मूल्य (₹/क्विंटल)", "ta": "சந்தை விலை (₹/குவிண்டால்)"},
    "farmer_rainfall": {"en": "Annual Rainfall (mm)", "hi": "वार्षिक वर्षा (मिमी)", "ta": "ஆண்டு மழையளவு (மிமீ)"},
    "farmer_loan_amount": {"en": "Loan Amount Requested (₹)", "hi": "अनुरोधित ऋण राशि (₹)", "ta": "கோரப்பட்ட கடன் தொகை (₹)"},
    "farmer_step3": {"en": "✅ Step 3 — Review & Submit Application", "hi": "✅ चरण 3 — समीक्षा करें और आवेदन जमा करें", "ta": "✅ படி 3 — மதிப்பாய்வு செய்து விண்ணப்பத்தை சமர்ப்பிக்கவும்"},
    "farmer_upload_docs_first": {
        "en": "📋 Upload and verify all documents in Step 1 to unlock submission.",
        "hi": "📋 सबमिशन अनलॉक करने के लिए चरण 1 में सभी दस्तावेज़ अपलोड और सत्यापित करें।",
        "ta": "📋 சமர்ப்பிப்பதைத் திறக்க படி 1 இல் அனைத்து ஆவணங்களையும் பதிவேற்றி சரிபார்க்கவும்.",
    },
    "farmer_enter_name": {
        "en": "📋 Enter your name in Step 2 to proceed.",
        "hi": "📋 आगे बढ़ने के लिए चरण 2 में अपना नाम दर्ज करें।",
        "ta": "📋 தொடர படி 2 இல் உங்கள் பெயரை உள்ளிடவும்.",
    },
    "farmer_confirm_info": {
        "en": "I confirm all information provided is accurate and documents are genuine.",
        "hi": "मैं पुष्टि करता/करती हूँ कि सभी जानकारी सही है और दस्तावेज़ असली हैं।",
        "ta": "வழங்கப்பட்ட அனைத்து தகவல்களும் துல்லியமானவை மற்றும் ஆவணங்கள் உண்மையானவை என்பதை உறுதிப்படுத்துகிறேன்.",
    },
    "farmer_submit_btn": {"en": "📨 Submit Loan Application", "hi": "📨 ऋण आवेदन जमा करें", "ta": "📨 கடன் விண்ணப்பத்தை சமர்ப்பிக்கவும்"},
    "farmer_check_confirm": {"en": "Please check the confirmation box to proceed.", "hi": "आगे बढ़ने के लिए पुष्टि बॉक्स चेक करें।", "ta": "தொடர உறுதிப்படுத்தல் பெட்டியை சரிபார்க்கவும்."},
    "farmer_submitted_title": {
        "en": "🎉 Application Submitted Successfully!",
        "hi": "🎉 आवेदन सफलतापूर्वक जमा हो गया!",
        "ta": "🎉 விண்ணப்பம் வெற்றிகரமாக சமர்ப்பிக்கப்பட்டது!",
    },
    "farmer_submitted_desc": {
        "en": "Your application is now under review by the lender. Check \"My Applications\" to track status.",
        "hi": "आपका आवेदन अब ऋणदाता द्वारा समीक्षा के अधीन है। स्थिति ट्रैक करने के लिए \"मेरे आवेदन\" देखें।",
        "ta": "உங்கள் விண்ணப்பம் இப்போது கடன் வழங்குநரால் மதிப்பாய்வு செய்யப்படுகிறது. நிலையைக் கண்காணிக்க \"எனது விண்ணப்பங்கள்\" பார்க்கவும்.",
    },
    "farmer_my_apps_title": {"en": "📂 My Applications", "hi": "📂 मेरे आवेदन", "ta": "📂 எனது விண்ணப்பங்கள்"},
    "farmer_no_apps": {
        "en": "You haven't submitted any loan applications yet. Go to **New Application** to submit one.",
        "hi": "आपने अभी तक कोई ऋण आवेदन नहीं किया है। एक जमा करने के लिए **नया आवेदन** पर जाएं।",
        "ta": "நீங்கள் இதுவரை கடன் விண்ணப்பங்கள் எதையும் சமர்ப்பிக்கவில்லை. ஒன்றை சமர்ப்பிக்க **புதிய விண்ணப்பம்** க்கு செல்லவும்.",
    },
    "farmer_lender_notes": {"en": "📝 Lender Notes: {notes}", "hi": "📝 ऋणदाता नोट्स: {notes}", "ta": "📝 கடன் வழங்குநர் குறிப்புகள்: {notes}"},

    # ── Farmer labels in summary ──
    "label_farmer": {"en": "Farmer", "hi": "किसान", "ta": "விவசாயி"},
    "label_location": {"en": "Location", "hi": "स्थान", "ta": "இடம்"},
    "label_crop": {"en": "Crop", "hi": "फसल", "ta": "பயிர்"},
    "label_production": {"en": "Production", "hi": "उत्पादन", "ta": "உற்பத்தி"},
    "label_loan_amount": {"en": "Loan Amount", "hi": "ऋण राशि", "ta": "கடன் தொகை"},
    "label_rainfall": {"en": "Rainfall", "hi": "वर्षा", "ta": "மழையளவு"},

    # ── Chatbot ──
    "chat_title": {"en": "💬 AgriLend Assistant", "hi": "💬 AgriLend सहायक", "ta": "💬 AgriLend உதவியாளர்"},
    "chat_header": {"en": "🤖 AgriLend AI Assistant", "hi": "🤖 AgriLend AI सहायक", "ta": "🤖 AgriLend AI உதவியாளர்"},
    "chat_subtitle": {"en": "Ask about eligibility, rates, status", "hi": "पात्रता, दरें, स्थिति के बारे में पूछें", "ta": "தகுதி, விகிதங்கள், நிலை பற்றி கேளுங்கள்"},
    "chat_welcome": {
        "en": "🙏 **Namaste!** Ask me anything about:\n- Loan eligibility\n- Documents needed\n- Interest rates\n- Application status",
        "hi": "🙏 **नमस्ते!** मुझसे कुछ भी पूछें:\n- ऋण पात्रता\n- आवश्यक दस्तावेज़\n- ब्याज दरें\n- आवेदन स्थिति",
        "ta": "🙏 **வணக்கம்!** என்னிடம் எதையும் கேளுங்கள்:\n- கடன் தகுதி\n- தேவையான ஆவணங்கள்\n- வட்டி விகிதங்கள்\n- விண்ணப்ப நிலை",
    },
    "chat_eligibility": {"en": "✅ Eligibility", "hi": "✅ पात्रता", "ta": "✅ தகுதி"},
    "chat_documents": {"en": "📄 Documents", "hi": "📄 दस्तावेज़", "ta": "📄 ஆவணங்கள்"},
    "chat_rates": {"en": "💰 Rates", "hi": "💰 दरें", "ta": "💰 விகிதங்கள்"},
    "chat_status": {"en": "📋 Status", "hi": "📋 स्थिति", "ta": "📋 நிலை"},
    "chat_placeholder": {"en": "Ask about loans, eligibility...", "hi": "ऋण, पात्रता के बारे में पूछें...", "ta": "கடன், தகுதி பற்றி கேளுங்கள்..."},

    # ── Lender Page ──
    "lender_nav_overview": {"en": "📊 Overview", "hi": "📊 अवलोकन", "ta": "📊 கண்ணோட்டம்"},
    "lender_nav_apps": {"en": "📋 Loan Applications", "hi": "📋 ऋण आवेदन", "ta": "📋 கடன் விண்ணப்பங்கள்"},
    "lender_nav_risk": {"en": "🔍 Risk Analyzer", "hi": "🔍 जोखिम विश्लेषक", "ta": "🔍 இடர் பகுப்பாய்வி"},
    "lender_nav_docs": {"en": "📄 Document Verifications", "hi": "📄 दस्तावेज़ सत्यापन", "ta": "📄 ஆவண சரிபார்ப்புகள்"},
    "lender_nav_market": {"en": "📰 Market Intel", "hi": "📰 बाजार जानकारी", "ta": "📰 சந்தை தகவல்"},
    "lender_dashboard_title": {"en": "🏦 Lender Risk Monitoring Dashboard", "hi": "🏦 ऋणदाता जोखिम निगरानी डैशबोर्ड", "ta": "🏦 கடன் வழங்குநர் இடர் கண்காணிப்பு டாஷ்போர்டு"},
    "lender_dashboard_desc": {
        "en": "Monitor applications, assess risk, review documents, track markets",
        "hi": "आवेदनों की निगरानी करें, जोखिम का आकलन करें, दस्तावेज़ों की समीक्षा करें, बाजारों को ट्रैक करें",
        "ta": "விண்ணப்பங்களைக் கண்காணிக்கவும், இடரை மதிப்பிடவும், ஆவணங்களை மதிப்பாய்வு செய்யவும், சந்தைகளைக் கண்காணிக்கவும்",
    },
    "lender_sections": {"en": "📌 Dashboard Sections", "hi": "📌 डैशबोर्ड अनुभाग", "ta": "📌 டாஷ்போர்டு பிரிவுகள்"},
    "lender_api_keys": {"en": "🔑 API Keys *(optional)*", "hi": "🔑 API कुंजियाँ *(वैकल्पिक)*", "ta": "🔑 API விசைகள் *(விருப்பம்)*"},
    "lender_overview": {"en": "📊 Portfolio Overview", "hi": "📊 पोर्टफोलियो अवलोकन", "ta": "📊 போர்ட்ஃபோலியோ கண்ணோட்டம்"},
    "lender_no_apps": {
        "en": "No loan applications received yet. Applications will appear here when farmers submit them.",
        "hi": "अभी तक कोई ऋण आवेदन प्राप्त नहीं हुआ। किसान जमा करने पर आवेदन यहाँ दिखाई देंगे।",
        "ta": "இதுவரை கடன் விண்ணப்பங்கள் எதுவும் பெறப்படவில்லை. விவசாயிகள் சமர்ப்பிக்கும் போது விண்ணப்பங்கள் இங்கே தோன்றும்.",
    },
    "lender_total_apps": {"en": "Total Applications", "hi": "कुल आवेदन", "ta": "மொத்த விண்ணப்பங்கள்"},
    "lender_portfolio_val": {"en": "Portfolio Value", "hi": "पोर्टफोलियो मूल्य", "ta": "போர்ட்ஃபோலியோ மதிப்பு"},
    "lender_avg_risk": {"en": "Avg. Risk Score", "hi": "औसत जोखिम स्कोर", "ta": "சராசரி இடர் மதிப்பெண்"},
    "lender_high_risk_alerts": {"en": "High Risk Alerts", "hi": "उच्च जोखिम अलर्ट", "ta": "அதிக இடர் எச்சரிக்கைகள்"},
    "lender_pending_review": {"en": "Pending Review", "hi": "समीक्षा लंबित", "ta": "மதிப்பாய்வு நிலுவையில்"},
    "lender_approved": {"en": "Approved", "hi": "स्वीकृत", "ta": "அங்கீகரிக்கப்பட்டது"},
    "lender_rejected": {"en": "Rejected", "hi": "अस्वीकृत", "ta": "நிராகரிக்கப்பட்டது"},
    "lender_risk_dist": {"en": "Risk Distribution", "hi": "जोखिम वितरण", "ta": "இடர் விநியோகம்"},
    "lender_low_risk": {"en": "Low Risk", "hi": "कम जोखिम", "ta": "குறைந்த இடர்"},
    "lender_medium_risk": {"en": "Medium Risk", "hi": "मध्यम जोखिम", "ta": "மிதமான இடர்"},
    "lender_high_risk": {"en": "High Risk", "hi": "उच्च जोखिम", "ta": "அதிக இடர்"},
    "lender_recent_alerts": {"en": "🚨 Recent Alerts", "hi": "🚨 हाल के अलर्ट", "ta": "🚨 சமீபத்திய எச்சரிக்கைகள்"},
    "lender_no_alerts": {"en": "✅ No risk alerts — all applications are low risk.", "hi": "✅ कोई जोखिम अलर्ट नहीं — सभी आवेदन कम जोखिम वाले हैं।", "ta": "✅ இடர் எச்சரிக்கைகள் இல்லை — அனைத்து விண்ணப்பங்களும் குறைந்த இடர்."},
    "lender_apps_title": {"en": "📋 Loan Applications", "hi": "📋 ऋण आवेदन", "ta": "📋 கடன் விண்ணப்பங்கள்"},
    "lender_approve": {"en": "✅ Approve", "hi": "✅ स्वीकृत करें", "ta": "✅ அங்கீகரி"},
    "lender_reject": {"en": "❌ Reject", "hi": "❌ अस्वीकार करें", "ta": "❌ நிராகரி"},
    "lender_contact": {"en": "📞 Contact Farmer", "hi": "📞 किसान से संपर्क करें", "ta": "📞 விவசாயியைத் தொடர்புகொள்"},
    "lender_risk_analyzer": {"en": "🔍 Borrower Risk Analyzer", "hi": "🔍 उधारकर्ता जोखिम विश्लेषक", "ta": "🔍 கடன் வாங்குபவர் இடர் பகுப்பாய்வி"},
    "lender_risk_desc": {
        "en": "Analyze risk for any borrower profile using the AI model, weather, commodity prices, and news sentiment.",
        "hi": "AI मॉडल, मौसम, कमोडिटी कीमतों और समाचार भावना का उपयोग करके किसी भी उधारकर्ता प्रोफ़ाइल के लिए जोखिम का विश्लेषण करें।",
        "ta": "AI மாதிரி, வானிலை, பொருள் விலைகள் மற்றும் செய்தி மனநிலை பயன்படுத்தி எந்த கடன் வாங்குபவர் சுயவிவரத்திற்கும் இடரை பகுப்பாய்வு செய்யவும்.",
    },
    "lender_run_analysis": {"en": "🔍 Run Complete Risk Analysis", "hi": "🔍 पूर्ण जोखिम विश्लेषण चलाएं", "ta": "🔍 முழுமையான இடர் பகுப்பாய்வை இயக்கவும்"},

    # ── Language selector ──
    "language_label": {"en": "🌐 Language", "hi": "🌐 भाषा", "ta": "🌐 மொழி", "te": "🌐 భాష"},

    # ── Onboarding Assistant ──
    "onb_nav": {"en": "🤝 Onboarding Assistant", "hi": "🤝 ऑनबोर्डिंग सहायक", "ta": "🤝 ஆன்போர்டிங் உதவியாளர்", "te": "🤝 ఆన్‌బోర్డింగ్ సహాయకం"},
    "onb_title": {"en": "🤝 Farmer Onboarding Assistant", "hi": "🤝 किसान ऑनबोर्डिंग सहायक", "ta": "🤝 விவசாயி ஆன்போர்டிங் உதவியாளர்", "te": "🤝 రైతు ఆన్‌బోర్డింగ్ సహాయకం"},
    "onb_desc": {
        "en": "Complete your loan application easily — just chat with me in your language!",
        "hi": "अपना ऋण आवेदन आसानी से पूरा करें — बस अपनी भाषा में मुझसे बात करें!",
        "ta": "உங்கள் கடன் விண்ணப்பத்தை எளிதாக நிரப்புங்கள் — உங்கள் மொழியில் என்னிடம் பேசுங்கள்!",
        "te": "మీ రుణ దరఖాస్తును సులభంగా పూర్తి చేయండి — మీ భాషలో నాతో మాట్లాడండి!",
    },
    "onb_progress": {"en": "Overall Progress", "hi": "कुल प्रगति", "ta": "ஒட்டுமொத்த முன்னேற்றம்", "te": "మొత్తం పురోగతి"},
    "onb_step_personal": {"en": "Personal Details", "hi": "व्यक्तिगत विवरण", "ta": "தனிப்பட்ட விவரங்கள்", "te": "వ్యక్తిగత వివరాలు"},
    "onb_step_crop": {"en": "Crop & Land", "hi": "फसल और भूमि", "ta": "பயிர் & நிலம்", "te": "పంట & భూమి"},
    "onb_step_loan": {"en": "Loan Details", "hi": "ऋण विवरण", "ta": "கடன் விவரங்கள்", "te": "రుణ వివరాలు"},
    "onb_step_documents": {"en": "Documents", "hi": "दस्तावेज़", "ta": "ஆவணங்கள்", "te": "పత్రాలు"},
    "onb_step_review": {"en": "Review & Submit", "hi": "समीक्षा और जमा करें", "ta": "மதிப்பாய்வு & சமர்ப்பிக்கவும்", "te": "సమీక్ష & సమర్పించండి"},
    "onb_doc_aadhaar": {"en": "Aadhaar Card", "hi": "आधार कार्ड", "ta": "ஆதார் அட்டை", "te": "ఆధార్ కార్డ్"},
    "onb_doc_land": {"en": "Land Record", "hi": "भूमि रिकॉर्ड", "ta": "நிலப் பதிவு", "te": "భూమి రికార్డ్"},
    "onb_doc_bank": {"en": "Bank Statement", "hi": "बैंक स्टेटमेंट", "ta": "வங்கி அறிக்கை", "te": "బ్యాంక్ స్టేట్‌మెంట్"},
    "onb_welcome": {
        "en": "🙏 **Namaste!** I'm your onboarding assistant. I'll help you complete your loan application step by step.\n\nYou can type in **English, Hindi, Tamil, or Telugu** — I understand all!\n\nLet's begin! 👇",
        "hi": "🙏 **नमस्ते!** मैं आपका ऑनबोर्डिंग सहायक हूँ। मैं आपकी ऋण आवेदन चरण-दर-चरण पूरा करने में मदद करूँगा।\n\nआप **हिंदी, अंग्रेजी, तमिल या तेलुगु** में लिख सकते हैं — मैं सब समझता हूँ!\n\nचलिए शुरू करते हैं! 👇",
        "ta": "🙏 **வணக்கம்!** நான் உங்கள் ஆன்போர்டிங் உதவியாளர். படிப்படியாக உங்கள் கடன் விண்ணப்பத்தை நிரப்ப உதவுவேன்.\n\nநீங்கள் **தமிழ், ஆங்கிலம், ஹிந்தி அல்லது தெலுங்கு** மொழியில் எழுதலாம்!\n\nஆரம்பிக்கலாம்! 👇",
        "te": "🙏 **నమస్కారం!** నేను మీ ఆన్‌బోర్డింగ్ సహాయకుడిని. మీ రుణ దరఖాస్తును దశల వారీగా పూర్తి చేయడంలో సహాయపడతాను.\n\nమీరు **తెలుగు, ఆంగ్లం, హిందీ లేదా తమిళం**లో టైప్ చేయవచ్చు!\n\nమొదలుపెడదాం! 👇",
    },
    "onb_extracted": {
        "en": "✅ Got it! I've captured the following:",
        "hi": "✅ समझ गया! मैंने यह पकड़ लिया:",
        "ta": "✅ புரிந்தது! நான் பின்வருவனவற்றை பிடித்தேன்:",
        "te": "✅ అర్థమైంది! నేను ఈ క్రింది వాటిని గ్రహించాను:",
    },
    "onb_ask_more": {
        "en": "I still need: **{fields}**. Please provide them.",
        "hi": "मुझे अभी भी चाहिए: **{fields}**। कृपया बताएं।",
        "ta": "எனக்கு இன்னும் தேவை: **{fields}**. தயவுசெய்து வழங்கவும்.",
        "te": "నాకు ఇంకా కావాలి: **{fields}**. దయచేసి అందించండి.",
    },
    "onb_step_complete": {
        "en": "✅ Step complete! Moving to the next step...",
        "hi": "✅ चरण पूरा! अगले चरण पर जा रहे हैं...",
        "ta": "✅ படி முடிந்தது! அடுத்த படிக்கு செல்கிறோம்...",
        "te": "✅ దశ పూర్తయింది! తదుపరి దశకు వెళ్తున్నాం...",
    },
    "onb_chat_placeholder": {
        "en": "Type your details here... (any language)",
        "hi": "अपनी जानकारी यहाँ लिखें... (कोई भी भाषा)",
        "ta": "உங்கள் விவரங்களை இங்கே தட்டச்சு செய்யுங்கள்... (எந்த மொழியிலும்)",
        "te": "మీ వివరాలు ఇక్కడ టైప్ చేయండి... (ఏ భాషలోనైనా)",
    },
    "onb_voice_btn": {"en": "🎙️ Voice Input", "hi": "🎙️ आवाज़ इनपुट", "ta": "🎙️ குரல் உள்ளீடு", "te": "🎙️ వాయిస్ ఇన్‌పుట్"},
    "onb_voice_info": {
        "en": "🎙️ Voice input via Bhashini ASR — speak in your language and it will be transcribed automatically.",
        "hi": "🎙️ भाषिनी ASR के माध्यम से आवाज़ इनपुट — अपनी भाषा में बोलें, स्वचालित रूप से लिखा जाएगा।",
        "ta": "🎙️ பாஷிணி ASR வழியாக குரல் உள்ளீடு — உங்கள் மொழியில் பேசுங்கள், தானாக எழுதப்படும்.",
        "te": "🎙️ భాషిణి ASR ద్వారా వాయిస్ ఇన్‌పుట్ — మీ భాషలో మాట్లాడండి, స్వయంచాలకంగా వ్రాయబడుతుంది.",
    },
    "onb_doc_upload": {"en": "Upload {doc}", "hi": "{doc} अपलोड करें", "ta": "{doc} பதிவேற்றவும்", "te": "{doc} అప్‌లోడ్ చేయండి"},
    "onb_doc_verified": {"en": "✅ {doc} — Verified", "hi": "✅ {doc} — सत्यापित", "ta": "✅ {doc} — சரிபார்க்கப்பட்டது", "te": "✅ {doc} — ధృవీకరించబడింది"},
    "onb_doc_pending": {"en": "⏳ {doc} — Pending", "hi": "⏳ {doc} — लंबित", "ta": "⏳ {doc} — நிலுவையில்", "te": "⏳ {doc} — పెండింగ్‌లో"},
    "onb_review_title": {
        "en": "📋 Application Summary",
        "hi": "📋 आवेदन सारांश",
        "ta": "📋 விண்ணப்ப சுருக்கம்",
        "te": "📋 దరఖాస్తు సారాంశం",
    },
    "onb_submit_btn": {"en": "📨 Submit Application", "hi": "📨 आवेदन जमा करें", "ta": "📨 விண்ணப்பத்தை சமர்ப்பிக்கவும்", "te": "📨 దరఖాస్తు సమర్పించండి"},
    "onb_submitted": {
        "en": "🎉 Your application has been submitted successfully! Reference: **{ref_id}**",
        "hi": "🎉 आपका आवेदन सफलतापूर्वक जमा हो गया! संदर्भ: **{ref_id}**",
        "ta": "🎉 உங்கள் விண்ணப்பம் வெற்றிகரமாக சமர்ப்பிக்கப்பட்டது! குறிப்பு: **{ref_id}**",
        "te": "🎉 మీ దరఖాస్తు విజయవంతంగా సమర్పించబడింది! రిఫరెన్స్: **{ref_id}**",
    },
    "onb_restart": {"en": "🔄 Start New Application", "hi": "🔄 नया आवेदन शुरू करें", "ta": "🔄 புதிய விண்ணப்பம் தொடங்கவும்", "te": "🔄 కొత్త దరఖాస్తు ప్రారంభించండి"},
    "onb_field_name": {"en": "Name", "hi": "नाम", "ta": "பெயர்", "te": "పేరు"},
    "onb_field_phone": {"en": "Phone", "hi": "फ़ोन", "ta": "தொலைபேசி", "te": "ఫోన్"},
    "onb_field_state": {"en": "State", "hi": "राज्य", "ta": "மாநிலம்", "te": "రాష్ట్రం"},
    "onb_field_district": {"en": "District", "hi": "ज़िला", "ta": "மாவட்டம்", "te": "జిల్లా"},
    "onb_field_crop": {"en": "Crop", "hi": "फ़सल", "ta": "பயிர்", "te": "పంట"},
    "onb_field_land": {"en": "Land (acres)", "hi": "ज़मीन (एकड़)", "ta": "நிலம் (ஏக்கர்)", "te": "భూమి (ఎకరాలు)"},
    "onb_field_loan": {"en": "Loan Amount", "hi": "ऋण राशि", "ta": "கடன் தொகை", "te": "రుణ మొత్తం"},
    "onb_checklist": {"en": "📋 Document Checklist", "hi": "📋 दस्तावेज़ चेकलिस्ट", "ta": "📋 ஆவண சரிபார்ப்பு பட்டியல்", "te": "📋 పత్రాల చెక్‌లిస్ట్"},
    "onb_auto_filled": {
        "en": "✨ Auto-filled from your profile",
        "hi": "✨ आपकी प्रोफ़ाइल से स्वतः भरा गया",
        "ta": "✨ உங்கள் சுயவிவரத்தில் இருந்து தானாக நிரப்பப்பட்டது",
        "te": "✨ మీ ప్రొఫైల్ నుండి స్వయంచాలకంగా నింపబడింది",
    },
    "onb_language_detected": {
        "en": "🌐 Detected language: **{lang}**",
        "hi": "🌐 भाषा पहचानी गई: **{lang}**",
        "ta": "🌐 மொழி கண்டறியப்பட்டது: **{lang}**",
        "te": "🌐 భాష గుర్తించబడింది: **{lang}**",
    },
    "onb_confirm_details": {
        "en": "I confirm all information is accurate.",
        "hi": "मैं पुष्टि करता हूँ कि सभी जानकारी सही है।",
        "ta": "அனைத்து தகவல்களும் துல்லியமானவை என்பதை உறுதிப்படுத்துகிறேன்.",
        "te": "అన్ని సమాచారం ఖచ్చితమైనదని నేను ధృవీకరిస్తున్నాను.",
    },
}


def init_language():
    """Initialize language in session state."""
    if "language" not in st.session_state:
        st.session_state.language = "en"


def get_lang():
    """Get current language code."""
    return st.session_state.get("language", "en")


def t(key, **kwargs):
    """Get translated text for the current language.
    Supports {placeholder} formatting via kwargs.
    """
    lang = get_lang()
    entry = TRANSLATIONS.get(key, {})
    text = entry.get(lang, entry.get("en", key))
    if kwargs:
        text = text.format(**kwargs)
    return text


def render_language_selector():
    """Render a language selector widget. Call early in the app."""
    init_language()
    lang_options = list(LANGUAGES.keys())
    lang_labels = list(LANGUAGES.values())
    current_idx = lang_options.index(get_lang()) if get_lang() in lang_options else 0
    selected = st.selectbox(
        t("language_label"),
        options=lang_options,
        format_func=lambda x: LANGUAGES[x],
        index=current_idx,
        key="lang_selector",
    )
    if selected != st.session_state.language:
        st.session_state.language = selected
        st.rerun()
