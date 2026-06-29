import streamlit as st
st.title("🏳️‍🌈")
haight = st.number_input("how tall are u?", min_value=0, value=160, step=1)
if haight <= 175:
    st.warning("you are so short u need drinh millk 🥛")
else:
    st.success(" poon you are so talllllllllll 🥦")

    st.write("---")

    answer = st.radio("do youve gifriend ?", ["(nahh)", "(yeah)"], index=None)

    if answer == "(yeah)":
        st.error("i dont belive U ARE GAY!😡")

    elif answer == "(nahh)":
        st.info("YOU still have ME 😎😉")

    pump = st.radio("and DOOO U LOVE ME?", ["(yas)" , "(no)"], index=None)

    if pump == "(yas)":
        st.balloons()
        st.success("I LOVE U TOOOOOO 😍❤️")
    elif pump == "(no)":
        st.error("I SO SORRY 😢")
