import streamlit as st
from policy import blocked,in_session
st.title("Network Focus Blocker")
st.warning("Policy simulator only: does not change DNS or block actual traffic.")
deny=st.text_area("Blocked domains", "reddit.com\nyoutube.com").splitlines()
allow=st.text_area("Allowed domains").splitlines()
start=st.slider("Start hour",0,23,9)
end=st.slider("End hour",0,23,17)
hour=st.slider("Simulated current hour",0,23,12)
host=st.text_input("Test domain","www.reddit.com")
active=st.checkbox("Enable focus session",True) and in_session(hour,start,end)
st.metric("Policy decision","BLOCK" if blocked(host,deny,allow,active) else "ALLOW")
