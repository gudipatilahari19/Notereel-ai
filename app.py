import streamlit as st
import random

st.set_page_config(page_title="NoteReel AI", page_icon="🎬")
st.title("🎬 NoteReel AI")
st.write("Paste any notes, get a 30-sec Reel script!")

subject = st.selectbox("Subject select cheyyi:", ["General", "Maths", "Science", "History", "Coding", "Gen AI"])
notes = st.text_area("Nee notes / topic ikkada paste cheyyi:", height=150)
language = st.radio("Language:", ["Telugu-English Mix", "Simple English"])

if st.button("Generate Reel Script ✨"):
    if notes.strip() == "":
        st.warning("Mundu notes paste cheyyi!")
    else:
        topic = notes[:60]
        hooks = [
            f"Ee {topic}... neeku telusa? 30 secs lo full clarity!",
            f"Exam lo ee topic vasthe? Ila gurthu pettuko!",
            f"Stop scrolling! Ee one trick tho {topic} easy!"
        ]
        hook = random.choice(hooks)

        st.subheader("1. Hook (First 3 Secs)")
        st.success(hook)

        st.subheader("2. 30-Sec Reel Script")
        if language == "Telugu-English Mix":
            script = f"""[0-3s] {hook}
[3-10s] So, {topic} ante simple ga cheppalante... manam daily life lo chuse example tho chuddam.
[10-20s] Main point enti ante: {notes[:200]}... idi gurthu pettuko, exam lo direct ga adugutharu.
[20-30s] Ila gurthu pettuko - oka example, oka point, oka trick. Save chesko, friend ki share cheyyi!"""
        else:
            script = f"""[0-3s] {hook}
[3-10s] Let's understand {topic} in simple words.
[10-20s] Main idea: {notes[:200]}
[20-30s] Remember one example, one point, one trick. Save this and share!"""
        
        st.text_area("Copy this script:", script, height=200)

        st.subheader("3. Visual Ideas")
        st.write("• Hook time lo big text petti - 'Exam Trick!'")
        st.write("• Middle lo 1 diagram / example chupinchu")
        st.write("• Last lo 'Save & Share' ani pettu")

        st.subheader("4. Voiceover Text")
        st.info(script)
        st.balloons()
