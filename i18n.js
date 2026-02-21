import i18n from 'i18next';
import { initReactI18next } from 'react-i18next';
import LanguageDetector from 'i18next-browser-languagedetector';
import Backend from 'i18next-http-backend';

i18n
  .use(Backend)
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    debug: true,
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false, // not needed for react as it escapes by default
    },
    resources: {
      en: {
        translation: {
          "welcome": "Welcome to AgriBot",
          "ask_placeholder": "Ask a question...",
          "send": "Send",
          "upload_title": "Upload Document",
          "upload_placeholder": "Paste document content here...",
          "upload_btn": "Upload",
          "upload_success": "Document uploaded successfully",
          "upload_error": "Upload failed",
          "language": "Language",
          "source": "Source",
          "error_title": "Error"
        }
      },
      hi: {
        translation: {
          "welcome": "एग्रीबॉट में आपका स्वागत है",
          "ask_placeholder": "एक प्रश्न पूछें...",
          "send": "भेजें",
          "upload_title": "दस्तावेज़ अपलोड करें",
          "upload_placeholder": "दस्तावेज़ सामग्री यहाँ पेस्ट करें...",
          "upload_btn": "अपलोड करें",
          "upload_success": "दस्तावेज़ सफलतापूर्वक अपलोड किया गया",
          "upload_error": "अपलोड विफल",
          "language": "भाषा",
          "source": "स्रोत",
          "error_title": "त्रुटि"
        }
      },
      te: {
        translation: {
          "welcome": "एग्रीबॉट में आपका स्वागत है",
          "ask_placeholder": "प्रश्न पूछें...",
          "send": "भेजें",
          "upload_title": "दस्तावेज़ अपलोड करें",
          "upload_placeholder": "दस्तावेज़ यहाँ पेस्ट करें...",
          "upload_btn": "अपलोड करें",
          "upload_success": "दस्तावेज़ सफलतापूर्वक अपलोड किया गया",
          "upload_error": "अपलोड विफल",
          "language": "भाषा",
          "source": "स्रोत",
          "error_title": "त्रुटि"
        }
      }
    }
  });

export default i18n;
