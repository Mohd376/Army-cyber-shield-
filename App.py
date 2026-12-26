import streamlit as st
import re
from urllib.parse import urlparse

st.set_page_config(page_title="Army Cyber Shield", page_icon="🛡️")

st.title("🛡️ Indian Army Cyber Shield")
st.subheader("Anti-Phishing & Honeytrap Protection System")
st.write("Anjaan links, WhatsApp messages, aur Honeytrap chats ko yahan check karein.")

tab1, tab2 = st.tabs(["🔗 Link Scanner", "💬 WhatsApp / Honeytrap Check"])

# --- TAB 1: LINK SCANNER ---
with tab1:
    url = st.text_input("Yahan suspicious link (URL) paste karein:", placeholder="https://example.com")

    def check_link(link):
        reasons = []
        score = 0
        if not link.startswith("https://"):
            score += 30
            reasons.append("Link surakshit nahi hai (HTTPS missing hai).")
        parsed = urlparse(link)
        domain = parsed.netloc
        if re.match(r"^\d{1,3}(\.\d{1,3}){3}$", domain):
            score += 50
            reasons.append("Website naam ki jagah direct IP address use ho raha hai (Hacking ka khatra).")
        if "@" in link or "-" in domain:
            score += 20
            reasons.append("Domain mein ajeeb symbols (@ ya -) hain, jo fake websites mein hote hain.")
        suspicious_words = ['login', 'verify', 'update', 'army-gift', 'free', 'bonus', 'kyc', 'bank', 'welfare', 'apk']
        for word in suspicious_words:
            if word in link.lower():
                score += 25
                reasons.append(f"Link mein khatarnak shabd '{word}' chhupa hai.")
        shorteners = ['bit.ly', 'tinyurl', 't.co', 'goo.gl', 'is.gd']
        if any(s in domain.lower() for s in shorteners):
            score += 30
            reasons.append("Ye ek chhota kiya hua (shortened) link hai, jo asli website chhupa raha hai.")
        return score, reasons

    if st.button("🔍 Scan Link"):
        if url:
            if not url.startswith("http"):
                url = "http://" + url
            score, reasons = check_link(url)
            st.divider()
            if score >= 50:
                st.error("🚨 DANGER: Ye ek Phishing / Hacking Link ho sakta hai! Ise bilkul na kholein.")
            elif score >= 20:
                st.warning("⚠️ WARNING: Ye link thoda sandigdh (suspicious) lag raha hai. Savdhaan rahein.")
            else:
                st.success("✅ SAFE: Is link mein koi bada khatra nahi dikha.")
            if reasons:
                st.write("**Khatre ke kaaran:**")
                for r in reasons:
                    st.write(f"- {r}")
        else:
            st.info("Kripya pehle upar box mein koi link paste karein.")

# --- TAB 2: WHATSAPP & HONEYTRAP DETECTOR ---
with tab2:
    msg = st.text_area("Yahan WhatsApp message ya chat paste karein:", placeholder="Yahan message paste karein...")

    def check_message(text):
        reasons = []
        score = 0
        t = text.lower()
        
        honeytrap_words = ['friendship', 'lonely', 'video call', 'nude', 'private pic', 'secret', 'posting', 'unit location', 'cantonment', 'movement', 'duty', 'officer', 'military']
        scam_words = ['lottery', 'prize', 'winner', 'kyc', 'block', 'otp', 'urgent', 'free gift', 'canteen card', 'csd', 'army welfare', 'apk', 'download']
        
        for w in honeytrap_words:
            if w in t:
                score += 30
                reasons.append(f"Honeytrap / Espionage sanket: Message mein '{w}' jaisa shabd hai.")
                
        for w in scam_words:
            if w in t:
                score += 25
                reasons.append(f"Scam / Fraud sanket: Message mein '{w}' ka lalach ya darr dikhaya gaya hai.")
                
        if "http://" in t or "https://" in t or "bit.ly" in t or ".apk" in t:
            score += 35
            reasons.append("Message ke andar koi anjaan link ya APK file bheji gayi hai.")
            
        if re.search(r"\+92|\+44|\+1|\+86", text):
            score += 40
            reasons.append("Videshi (International) number ka zikr ya code dikh raha hai.")

        return score, reasons

    if st.button("🕵️ Scan Message"):
        if msg:
            score, reasons = check_message(msg)
            st.divider()
            if score >= 50:
                st.error("🚨 HIGH ALERT (HONEYTRAP / SCAM): Ye message khatarnak hai! Koi bhi personal ya unit ki jaankari share na karein aur number block karein.")
            elif score >= 20:
                st.warning("⚠️ SUSPICIOUS: Is message mein kuch sandigdh baatein hain. Anjaan vyakti par bharosa na karein.")
            else:
                st.success("✅ NORMAL: Is message mein koi bada honeytrap ya scam pattern nahi mila.")
            if reasons:
                st.write("**Pakde gaye sanket (Red Flags):**")
                for r in reasons:
                    st.write(f"- {r}")
        else:
            st.info("Kripya pehle upar box mein koi WhatsApp message paste karein.")

st.divider()
st.caption("Developed by Mohd Sakil | Indian Army Cyber Security Initiative 🇮🇳")


