import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';

// Translation resources
const resources = {
    en: {
        translation: {
            // Common
            "welcome": "Welcome to Pleiadess",
            "login": "Login",
            "register": "Register",
            "logout": "Logout",
            "email": "Email",
            "password": "Password",
            "fullName": "Full Name",
            "phone": "Phone",
            "submit": "Submit",
            "cancel": "Cancel",
            "save": "Save",
            "delete": "Delete",
            "edit": "Edit",
            "back": "Back",
            "next": "Next",
            "previous": "Previous",
            "loading": "Loading...",
            "error": "Error",
            "success": "Success",

            // Auth
            "signIn": "Sign In",
            "signUp": "Sign Up",
            "forgotPassword": "Forgot Password?",
            "resetPassword": "Reset Password",
            "createAccount": "Create Account",
            "alreadyHaveAccount": "Already have an account?",
            "dontHaveAccount": "Don't have an account?",
            "emailRequired": "Email is required",
            "passwordRequired": "Password is required",
            "invalidEmail": "Invalid email address",
            "passwordMinLength": "Password must be at least 8 characters",

            // Roles
            "influencer": "Influencer",
            "advertiser": "Advertiser",
            "selectRole": "Select Your Role",
            "iAmInfluencer": "I am an Influencer",
            "iAmAdvertiser": "I am an Advertiser",

            // Dashboard
            "dashboard": "Dashboard",
            "welcomeBack": "Welcome back",
            "influencerWelcome": "Your creator hub awaits",
            "advertiserWelcome": "Manage your campaigns",
            "profile": "Profile",
            "campaigns": "Campaigns",
            "activeCampaigns": "Active Campaigns",
            "totalCampaigns": "Total Campaigns",
            "completedCampaigns": "Completed Campaigns",
            "earnings": "Earnings",
            "totalEarned": "Total Earned",
            "totalSpent": "Total Spent",
            "settings": "Settings",
            "complaints": "Complaints",
            "profileViews": "Profile Views",
            "totalBudget": "Total Budget",
            "avgEngagement": "Avg Engagement",
            "totalApplicants": "Total Applicants",
            "totalReach": "Total Reach",
            "rating": "Rating",
            "influencersHired": "Influencers Hired",

            // Profile
            "myProfile": "My Profile",
            "editProfile": "Edit Profile",
            "aboutMe": "About Me",
            "specialization": "Specialization",
            "portfolio": "Portfolio",
            "pricing": "Pricing",
            "socialMedia": "Social Media",
            "followers": "Followers",
            "verificationBadge": "Verification Badge",

            // Campaigns
            "myCampaigns": "My Campaigns",
            "createCampaign": "Create Campaign",
            "campaignDetails": "Campaign Details",
            "budget": "Budget",
            "timeline": "Timeline",
            "status": "Status",
            "pending": "Pending",
            "active": "Active",
            "completed": "Completed",
            "cancelled": "Cancelled",

            // Payments
            "payments": "Payments",
            "paymentHistory": "Payment History",
            "withdraw": "Withdraw",
            "totalEarnings": "Total Earnings",
            "pendingPayments": "Pending Payments",
            "availableBalance": "Available Balance",

            // Settings
            "languagePreference": "Language Preference",
            "themePreference": "Theme Preference",
            "light": "Light",
            "dark": "Dark",
            "notifications": "Notifications",
            "security": "Security",
            "twoFactorAuth": "Two-Factor Authentication",
            "enable2FA": "Enable 2FA",
            "disable2FA": "Disable 2FA",

            // Messages
            "loginSuccess": "Successfully logged in!",
            "loginError": "Login failed. Please check your credentials.",
            "registerSuccess": "Registration successful! Welcome aboard!",
            "registerError": "Registration failed. Please try again.",
            "profileUpdated": "Profile updated successfully!",
            "settingsSaved": "Settings saved successfully!",
            "errorOccurred": "An error occurred. Please try again.",
        }
    },
    hi: {
        translation: {
            // Common
            "welcome": "Pleiadess में आपका स्वागत है",
            "login": "लॉग इन करें",
            "register": "पंजीकरण करें",
            "logout": "लॉग आउट",
            "email": "ईमेल",
            "password": "पासवर्ड",
            "fullName": "पूरा नाम",
            "phone": "फोन",
            "submit": "जमा करें",
            "cancel": "रद्द करें",
            "save": "सहेजें",
            "delete": "हटाएं",
            "edit": "संपादित करें",
            "back": "वापस",
            "next": "अगला",
            "previous": "पिछला",
            "loading": "लोड हो रहा है...",
            "error": "त्रुटि",
            "success": "सफलता",

            // Auth
            "signIn": "साइन इन करें",
            "signUp": "साइन अप करें",
            "forgotPassword": "पासवर्ड भूल गए?",
            "resetPassword": "पासवर्ड रीसेट करें",
            "createAccount": "खाता बनाएं",
            "alreadyHaveAccount": "क्या आपके पास पहले से एक खाता है?",
            "dontHaveAccount": "खाता नहीं है?",

            // Roles
            "influencer": "इन्फ्लुएंसर",
            "advertiser": "विज्ञापनदाता",
            "selectRole": "अपनी भूमिका चुनें",
            "iAmInfluencer": "मैं एक इन्फ्लुएंसर हूं",
            "iAmAdvertiser": "मैं एक विज्ञापनदाता हूं",

            // Dashboard
            "dashboard": "डैशबोर्ड",
            "profile": "प्रोफाइल",
            "campaigns": "अभियान",
            "earnings": "कमाई",
            "settings": "सेटिंग्स",
            "complaints": "शिकायतें",

            // Messages
            "loginSuccess": "सफलतापूर्वक लॉग इन हो गए!",
            "loginError": "लॉगिन विफल। कृपया अपनी साख जांचें।",
            "registerSuccess": "पंजीकरण सफल! स्वागत है!",
            "registerError": "पंजीकरण विफल। कृपया पुनः प्रयास करें।",
        }
    },
    ta: {
        translation: {
            // Common
            "welcome": "Pleiadess-க்கு வரவேற்கிறோம்",
            "login": "உள்நுழைய",
            "register": "பதிவு செய்ய",
            "logout": "வெளியேறு",
            "email": "மின்னஞ்சல்",
            "password": "கடவுச்சொல்",
            "fullName": "முழு பெயர்",
            "phone": "தொலைபேசி",
            "submit": "சமர்ப்பிக்க",
            "cancel": "ரத்து செய்",
            "save": "சேமி",
            "delete": "நீக்கு",
            "edit": "திருத்து",
            "back": "பின்",
            "next": "அடுத்து",
            "previous": "முந்தைய",
            "loading": "ஏற்றுகிறது...",
            "error": "பிழை",
            "success": "வெற்றி",

            // Auth
            "signIn": "உள்நுழைய",
            "signUp": "பதிவு செய்ய",
            "forgotPassword": "கடவுச்சொல்லை மறந்துவிட்டீர்களா?",
            "resetPassword": "கடவுச்சொல்லை மீட்டமை",
            "createAccount": "கணக்கை உருவாக்கு",
            "alreadyHaveAccount": "ஏற்கனவே கணக்கு உள்ளதா?",
            "dontHaveAccount": "கணக்கு இல்லையா?",

            // Roles
            "influencer": "செல்வாக்குடையவர்",
            "advertiser": "விளம்பரதாரர்",
            "selectRole": "உங்கள் பங்கைத் தேர்வுசெய்க",
            "iAmInfluencer": "நான் ஒரு செல்வாக்குடையவர்",
            "iAmAdvertiser": "நான் ஒரு விளம்பரதாரர்",

            // Dashboard
            "dashboard": "டாஷ்போர்டு",
            "profile": "சுயவிவரம்",
            "campaigns": "பிரச்சாரங்கள்",
            "earnings": "வருமானம்",
            "settings": "அமைப்புகள்",
            "complaints": "புகார்கள்",

            // Messages
            "loginSuccess": "வெற்றிகரமாக உள்நுழைந்தீர்கள்!",
            "loginError": "உள்நுழைவு தோல்வியுற்றது. உங்கள் நற்சான்றிதழ்களைச் சரிபார்க்கவும்.",
            "registerSuccess": "பதிவு வெற்றியடைந்தது! வரவேற்கிறோம்!",
            "registerError": "பதிவு தோல்வியடைந்தது. மீண்டும் முயற்சிக்கவும்.",
        }
    }
};

i18n
    .use(LanguageDetector)
    .use(initReactI18next)
    .init({
        resources,
        fallbackLng: 'en',
        debug: false,

        interpolation: {
            escapeValue: false, // React already escapes
        },

        detection: {
            order: ['localStorage', 'navigator'],
            caches: ['localStorage'],
        }
    });

export default i18n;
