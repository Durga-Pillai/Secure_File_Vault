# 🔐 Secure File Vault

A beginner-friendly Python cryptography project that allows users to securely encrypt and decrypt files using **AES-256-GCM** encryption.

Secure File Vault provides a simple web interface built with Streamlit, allowing users to protect their files using password-based encryption.

## ✨ Features

- 🔒 **File Encryption:** Encrypt files using AES-256-GCM.
- 🔓 **File Decryption:** Decrypt files using the correct password.
- 🔑 **Password-Based Key Derivation:** Uses PBKDF2-HMAC-SHA256 to derive a 256-bit encryption key.
- 🧂 **Random Salt:** Generates a unique random salt for each encryption.
- 🔐 **Secure Nonce Generation:** Generates a fresh random nonce for every encryption.
- 🛡️ **Data Integrity:** AES-GCM detects incorrect passwords and tampered encrypted files.
- 🔍 **Password Validation:** Checks password length and character requirements.
- 🌐 **Simple Web Interface:** Built using Streamlit.

## 🛠️ Technologies Used

- Python 3
- Streamlit
- Cryptography library
- AES-256-GCM
- PBKDF2-HMAC-SHA256

## 📁 Project Structure

```text
Secure-File-Vault/
│
├── app.py
├── encryption.py
├── decryption.py
├── security.py
├── test_encryption.py
├── requirements.txt
└── README.md
```

*Note: Include only the files that actually exist in your project. The current implementation uses both encryption and decryption functions in `encryption.py`.*

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd Secure-File-Vault
```

### 3. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it on Linux:

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file yet, create `requirements.txt` containing:

```text
cryptography
streamlit
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🚀 How to Use

### Encrypt a File

1. Open the Secure File Vault application.
2. Select the **Encrypt File** tab.
3. Upload the file you want to protect.
4. Enter a password that meets the password requirements.
5. Click **Encrypt File**.
6. Download the encrypted file.

### Decrypt a File

1. Select the **Decrypt File** tab.
2. Upload your encrypted file.
3. Enter the original encryption password.
4. Click **Decrypt File**.
5. Download your decrypted file.

## 🔬 Cryptographic Implementation

| Component | Purpose |
|---|---|
| AES-256-GCM | File encryption and authentication |
| PBKDF2-HMAC-SHA256 | Password-based key derivation |
| Random Salt | Makes each derived key unique |
| Random Nonce | Provides a fresh nonce for each encryption |
| Authentication Tag | Detects tampering and invalid passwords |

The encrypted file contains:

```text
[16-byte Salt] + [12-byte Nonce] + [Ciphertext and Authentication Tag]
```

## 🧪 Testing

Run the encryption and decryption test:

```bash
python test_encryption.py
```

The test verifies that:

- Original data can be encrypted.
- Encrypted data can be decrypted.
- Decrypted data matches the original.
- Incorrect passwords are rejected.

## 🔒 Security Notes

- Never share your encryption password.
- Keep a backup of your original files.
- Losing the password means the encrypted file cannot be recovered.
- Never reuse a nonce with the same AES-GCM key.
- This project is an educational prototype and has not undergone a professional security audit.

## 🎯 Project Objective

The objective of this project is to understand practical cryptography concepts, password-based key derivation, authenticated encryption, and secure file handling through a working Python application.
