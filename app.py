import streamlit as st
import random
import string

st.set_page_config(page_title="Secure Password Generator", page_icon="🔐")

st.title("🔐 Secure Password Generator")
st.write("Generate strong and secure passwords based on your preferences.")

st.divider()

# Password settings
length = st.slider("Password Length", 6, 40, 12)

col1, col2, col3 = st.columns(3)

with col1:
    use_letters = st.checkbox("Letters", True)

with col2:
    use_numbers = st.checkbox("Numbers", True)

with col3:
    use_symbols = st.checkbox("Symbols", True)

characters = ""

if use_letters:
    characters += string.ascii_letters

if use_numbers:
    characters += string.digits

if use_symbols:
    characters += string.punctuation

st.divider()

def password_strength(password):

    score = 0

    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    if len(password) >= 12:
        score += 1

    return score

if st.button("Generate Password"):

    if characters == "":
        st.warning("Please select at least one character type.")

    else:

        password = "".join(random.choice(characters) for _ in range(length))

        st.subheader("Generated Password")

        st.code(password)

        st.button("Copy Password")

        score = password_strength(password)

        if score <= 2:
            st.error("Strength: Weak")
        elif score == 3:
            st.warning("Strength: Moderate")
        else:
            st.success("Strength: Strong")

st.divider()

st.subheader("🔐 Security Tips")

st.write("""
• Use at least **12 characters**  
• Combine **letters, numbers, and symbols**  
• Avoid using personal information  
• Use a **unique password for each account**
""")