import streamlit as st

st.title("❤️ A Special Message ❤️")

password = st.text_input("Enter the password:", type="password")

if st.button("Open ❤️"):
    if password == "I LOVE YOU":
        st.success("❤️ I LOVE YOU TOO ❤️")
        st.write("You are very special to me.")
        st.write("I just wanted to make something special for you. ❤️")
        st.write("I love you so much! 🥰")
    else:
        st.error("Wrong password 😅")