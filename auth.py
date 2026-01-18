import streamlit as st

def login_user():
    st.subheader("🔐 Đăng nhập")

    username = st.text_input("Tên đăng nhập")
    password = st.text_input("Mật khẩu", type="password")

    if st.button("Đăng nhập"):
        if username and password:
            st.session_state.user = username
            st.success("Đăng nhập thành công")
            st.rerun()
        else:
            st.error("Vui lòng nhập đủ thông tin")
