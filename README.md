# 🔐 AutoVault
### Secure Multi-Cloud Backup System with AES-256 Encryption

![Python](https://img.shields.io/badge/Python-3.10-blue?style=flat&logo=python)
![Google Drive](https://img.shields.io/badge/Google%20Drive-API-green?style=flat&logo=googledrive)
![AES-256](https://img.shields.io/badge/Encryption-AES--256-red?style=flat)
![MEGA](https://img.shields.io/badge/MEGA-Cloud-orange?style=flat)
![Streamlit](https://img.shields.io/badge/Streamlit-App-ff4b4b?style=flat&logo=streamlit)
![SQLite](https://img.shields.io/badge/Audit-CSV%20Logs-yellow?style=flat)

---

## 🚀 What is AutoVault?

AutoVault is a production-level secure backup system that automatically encrypts your files using AES-256 encryption and backs them up to multiple cloud providers — just like enterprise backup solutions, but built from scratch using Python.

---

## 🎯 Problem it Solves

Traditional cloud backups are:
- ❌ Not encrypted — anyone who hacks your cloud can read your files
- ❌ Manual — you have to remember to backup
- ❌ Single cloud — if one provider fails, data is lost
- ❌ No audit trail — no record of what was backed up

AutoVault solves ALL of these:
- ✅ AES-256 encrypted before upload
- ✅ Automatic backup with one click
- ✅ Multi-cloud redundancy
- ✅ Complete CSV audit trail

User Files

↓

File Scanner

↓

SHA-256 Integrity Check (unique fingerprint)

↓

AES-256 Encryption Engine

↓

Smart Cloud Selection Engine

↓

┌──────────────┬──────────────┐

↓              ↓

Google Drive   MEGA Cloud

└──────────────┴──────────────┘

↓

CSV Audit Logger

↓

Streamlit Dashboard
---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python** | Core programming language |
| **Google Drive API** | Primary cloud storage |
| **MEGA Cloud** | Secondary cloud storage |
| **AES-256 (Fernet)** | Military-grade file encryption |
| **SHA-256** | File integrity verification |
| **OAuth2** | Secure Google authentication |
| **Streamlit** | Interactive web dashboard |
| **Pandas** | CSV audit log management |
| **Cryptography** | Encryption library |

---

## 🧠 Key Concepts

### AES-256 Encryption
Every file is encrypted before leaving your computer. Even if someone hacks your cloud storage, they see only unreadable encrypted data. The encryption key never leaves your device.

### SHA-256 Hashing
Every file gets a unique 64-character fingerprint. This detects duplicate files and verifies file integrity after download.

### Deduplication
AutoVault checks the SHA-256 hash before uploading. If the same file was already backed up, it skips the upload — saving storage space!

### Multi-Cloud Redundancy
Three backup modes:
- **Economy** — 1 cloud (saves storage)
- **Safe** — 2 clouds (balanced protection)
- **Maximum** — All clouds (maximum safety)

---

## 📁 Project Structure

AutoVault/

│

├── app.py              → Main Streamlit dashboard

├── drive_uploader.py   → Google Drive integration

├── mega_uploader.py    → MEGA cloud integration

├── encryptor.py        → AES-256 encryption engine

├── hasher.py           → SHA-256 integrity checker

├── logger.py           → CSV audit trail system

├── .gitignore          → Protects sensitive files

└── README.md           → Documentation

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/jyothika-ds/AutoVault.git
cd AutoVault
```

### 2. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install streamlit google-auth google-auth-oauthlib google-api-python-client cryptography pandas pycryptodome
```

### 4. Add Google credentials
- Go to Google Cloud Console
- Create a project → Enable Google Drive API
- Download credentials.json
- Place it in the AutoVault folder

### 5. Run the app
```bash
streamlit run app.py
```

---

## 📊 Features

### 📁 Backup Files Tab
- Upload single or multiple files
- Choose backup mode (Economy/Safe/Maximum)
- Real time progress tracking
- Automatic encryption before upload

### 📊 Dashboard Tab
- Google Drive storage overview
- Used vs available space
- Visual storage metrics

### 📋 Audit Logs Tab
- Complete backup history
- SHA-256 hash records
- Cloud provider tracking
- Download logs as CSV

---

## 🔐 Security Features

- ✅ AES-256 encryption (military grade)
- ✅ SHA-256 file integrity verification
- ✅ OAuth2 secure Google authentication
- ✅ Encryption key stored locally only
- ✅ Sensitive files excluded from GitHub via .gitignore
- ✅ Encrypted files unreadable without local key

---

## ⚠️ Important Security Notes

Never share these files:
- `credentials.json` — Google API credentials
- `secret.key` — Your encryption key
- `token.pickle` — Google login token

These are listed in .gitignore and never pushed to GitHub!

---

## 🔮 Future Enhancements

- [ ] OneDrive integration
- [ ] AWS S3 support
- [ ] Automatic scheduled backups
- [ ] File versioning system
- [ ] Email notifications on backup
- [ ] Decryption and restore feature
- [ ] Mobile application

---

## 👩‍💻 Developer

**Jyothika Suresh**
- 📍 Bengaluru, India
- 💼 Aspiring AIML Engineer
- 🔗 [LinkedIn](https://linkedin.com/in/jyothika-suresh-78770a2a8)
- 🐙 [GitHub](https://github.com/jyothika-ds)

---

## ⭐ If you found this useful, please star the repo!
---

## ⚙️ Production-Level Architecture
