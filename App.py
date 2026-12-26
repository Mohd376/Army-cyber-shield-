import streamlit as st
import re
from urllib.parse import urlparse

st.set_page_config(page_title="Army Cyber Shield", page_icon="🛡️")

st.title("🛡️ Indian Army Cyber Shield")
st.subheader("Anti-Phishing & Suspicious Link Scanner")
st.write("Kisi bhi anjaan WhatsApp link ya website ko click karne se pehle yahan check karein.")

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
        
    suspicious_words = ['login', 'verify', 'update', 'army-gift', 'free', 'bonus', 'kyc', 'bank', 'welfare']
    for word in suspicious_words:
        if word in link.lower():
            score += 25
            reasons.append(f"Link mein lalach ya darane wala shabd '{word}' chhupa hai.")
            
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

st.divider()
st.caption("Developed for Indian import streamlit as st
import re
from urllib.parse import urlparse

st.set_page_config(page_title="Army Cyber Shield", page_icon="🛡️")

st.title("🛡️ Indian Army Cyber Shield")
st.subheader("Anti-Phishing & Suspicious Link Scanner")
st.write("Kisi bhi anjaan WhatsApp link ya website ko click karne se pehle yahan check karein.")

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
        
    suspicious_words = ['login', 'verify', 'update', 'army-gift', 'free', 'bonus', 'kyc', 'bank', 'welfare']
    for word in suspicious_words:
        if word in link.lower():
            score += 25
            reasons.append(f"Link mein lalach ya darane wala shabd '{word}' chhupa hai.")
            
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

st.divider()
st.caption("Developed for Indian 
