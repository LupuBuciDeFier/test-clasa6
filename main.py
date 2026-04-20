import streamlit as st

# Configurare pagină
st.set_page_config(page_title="Test Info Clasa 6", page_icon="💻")

# Inițializare variabile de stare (pentru a ține minte click-urile)
if 'counter' not in st.session_state:
    st.session_state.counter = 0
if 'start_test' not in st.session_state:
    st.session_state.start_test = False

# --- INTRO ---
st.title("Test Clasa A 6 a C")
st.subheader("made by Lupu Alin")

# --- LOGICA BUTOANELOR ---
if not st.session_state.start_test:
    col1, col2 = st.columns(2)

    with col1:
        if st.button("Vreau test"):
            st.session_state.start_test = True
            st.rerun()

    with col2:
        # Butonul care se schimbă
        label_nu = "Nu vreau test"
        if st.session_state.counter >= 1: label_nu = "Sigur nu?"
        if st.session_state.counter >= 2: label_nu = "Te mai gândești?"
        if st.session_state.counter >= 3: label_nu = "Hai că e ușor..."
        if st.session_state.counter >= 4: label_nu = "Bine, DA!"

        if st.button(label_nu):
            st.session_state.counter += 1
            if st.session_state.counter > 4:
                st.session_state.start_test = True
            st.rerun()

# --- SECȚIUNEA TEST (Apare doar dacă start_test e True) ---
if st.session_state.start_test:
    st.write("---")
    st.header("Unitatea 3. Internet")

    # Definim întrebările și răspunsurile corecte
    q1 = st.radio("1. Care dintre următoarele este un program antivirus?", ["Paint", "Word", "Avast", "Pivot Animator"])
    q2 = st.radio("2. O adresă de email conține obligatoriu caracterul:", ["!", "@", "+", "/"])
    q3 = st.radio("3. Un dezavantaj al poștei electronice este:",
                  ["cost redus", "rapiditatea", "eficiența", "transmiterea de viruși"])
    q4 = st.radio("4. Parola cea mai sigură este:", ["Maria15", "lavi_2005", "I5_L1v1u!", "ionut16"])
    q5 = st.radio("5. Care dintre următoarele fișiere nu poate fi trimis pe email?",
                  ["joc.exe", "joc.docx", "joc.bmp", "joc.pptx"])
    q6 = st.radio("6. Platformă/portal care oferă servicii de e-mail este:",
                  ["Youtube", "Facebook", "Wikipedia", "Yahoo"])
    q7 = st.radio("7. Mesajele nesolicitate ajung în:", ["Inbox", "Spam", "Outbox", "Sent"])
    q8 = st.radio("8. Adresa destinatarului se scrie în câmpul:", ["TO", "CC", "BCC", "Subject"])
    q9 = st.radio("9. Un mesaj nu poate fi trimis simultan mai multor destinatari.", ["Adevărat", "Fals"])
    q10 = st.radio("10. În adresa de email alina@gmail.com, ce reprezintă alina?",
                   ["prenumele destinatarului", "un domeniu", "numele serverului", "numele utilizatorului"])

    if st.button("Finalizează Test"):
        score = 0
        if q1 == "Avast": score += 1
        if q2 == "@": score += 1
        if q3 == "transmiterea de viruși": score += 1
        if q4 == "I5_L1v1u!": score += 1
        if q5 == "joc.exe": score += 1
        if q6 == "Yahoo": score += 1
        if q7 == "Spam": score += 1
        if q8 == "TO": score += 1
        if q9 == "Fals": score += 1
        if q10 == "numele utilizatorului": score += 1

        st.success(f"Test finalizat! Nota ta este: {score}")
        if score == 10:
            st.balloons()