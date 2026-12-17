
import streamlit as st
from encryption import encrypt_file, decrypt_file
from security import check_password_strength
# Page configuration
st.set_page_config(
    page_title="Secure File Vault",
    page_icon="🔐",
    layout="centered"
)

# Application title
st.title("🔐 Secure File Vault")
st.write("Encrypt and decrypt your files securely using AES-256-GCM.")

st.divider()

# Two tabs
encrypt_tab, decrypt_tab = st.tabs(["🔒 Encrypt File", "🔓 Decrypt File"])

# ENCRYPTION SECTION

with encrypt_tab:
    st.subheader("Encrypt Your File")

    uploaded_file = st.file_uploader(
        "Choose a file to encrypt",
        key="encrypt_upload"
    )

    password = st.text_input(
        "Enter encryption password",
        type="password",
        key="encrypt_password"
    )

    if st.button("Encrypt File"):
        if uploaded_file is None:
            st.error("Please upload a file.")

        elif not password:
            st.error("Please enter a password.")

        else:
            is_strong, message = check_password_strength(password)

            if not is_strong:
                st.error(message)

            else:
                file_data = uploaded_file.getvalue()
                encrypted_data = encrypt_file(file_data, password)

                st.success("File encrypted successfully!")

                st.download_button(
                    label="Download Encrypted File",
                    data=encrypted_data,
                    file_name=uploaded_file.name + ".encrypted",
                    mime="application/octet-stream"
                )

# DECRYPTION SECTION
with decrypt_tab:
    st.subheader("Decrypt Your File")

    encrypted_file = st.file_uploader(
        "Choose an encrypted file",
        key="decrypt_upload"
    )

    decrypt_password = st.text_input(
        "Enter decryption password",
        type="password",
        key="decrypt_password"
    )

    if st.button("Decrypt File"):
        if encrypted_file is None:
            st.error("Please upload an encrypted file.")

        elif not decrypt_password:
            st.error("Please enter your password.")

        else:
            try:
                encrypted_data = encrypted_file.getvalue()

                decrypted_data = decrypt_file(
                    encrypted_data,
                    decrypt_password
                )

                st.success("File decrypted successfully!")

                original_name = encrypted_file.name.removesuffix(
                    ".encrypted"
                )

                st.download_button(
                    label="Download Decrypted File",
                    data=decrypted_data,
                    file_name=original_name,
                    mime="application/octet-stream"
                )

            except ValueError as e:
                st.error(str(e))
