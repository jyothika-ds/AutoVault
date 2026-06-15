import streamlit as st
import os
import hashlib
from cryptography.fernet import Fernet
import pandas as pd
from datetime import datetime

from hasher import calculate_sha256
from encryptor import generate_key, encrypt_file
from logger import log_backup, get_all_logs
from drive_uploader import upload_to_drive, get_drive_storage

# ─── PAGE CONFIG ────────────────────────────
st.set_page_config(
    page_title="AutoVault",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── KEY MANAGEMENT ─────────────────────────
KEY_FILE = "secret.key"

def load_or_create_key():
    """
    Load existing encryption key or create new one
    Why: We need same key every time to encrypt/decrypt!
    """
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as f:
            return f.read()
    else:
        key = generate_key()
        with open(KEY_FILE, "wb") as f:
            f.write(key)
        return key

# Load key when app starts
encryption_key = load_or_create_key()

# ─── SIDEBAR ────────────────────────────────
st.sidebar.image("https://img.icons8.com/fluency/96/cloud-backup-restore.png")
st.sidebar.title("⚙️ AutoVault Settings")
st.sidebar.markdown("---")

# Backup mode selection
st.sidebar.subheader("🔄 Backup Mode")
backup_mode = st.sidebar.radio(
    "Choose mode:",
    ["Economy (1 cloud)", "Safe (2 clouds)", "Maximum (All clouds)"],
    help="Economy saves storage, Maximum gives best protection!"
)

# MEGA credentials
st.sidebar.markdown("---")
st.sidebar.subheader("☁️ MEGA Credentials")
mega_email = st.sidebar.text_input("MEGA Email", type="default")
mega_password = st.sidebar.text_input("MEGA Password", type="password")

st.sidebar.markdown("---")
st.sidebar.info("🔐 All files are AES-256 encrypted before upload!")

# ─── MAIN UI ────────────────────────────────
st.title("🔐 AutoVault")
st.subheader("Secure Multi-Cloud Backup System")
st.markdown("*Your files. Encrypted. Safe. Always.*")
st.markdown("---")

# ─── TABS ───────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📁 Backup Files", "📊 Dashboard", "📋 Audit Logs"])

# ═══════════════════════════════════════════
# TAB 1 — BACKUP FILES
# ═══════════════════════════════════════════
with tab1:
    st.header("📁 Backup Your Files")
    
    uploaded_files = st.file_uploader(
        "Choose files to backup",
        accept_multiple_files=True,
        help="Select one or multiple files to backup securely!"
    )
    
    if uploaded_files:
        st.success(f"✅ {len(uploaded_files)} file(s) selected!")
        
        # Show selected files
        st.subheader("Selected Files:")
        for file in uploaded_files:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"📄 {file.name}")
            with col2:
                st.write(f"{round(file.size/1024, 2)} KB")
        
        st.markdown("---")
        
        # Backup button
        if st.button("🚀 Start Backup", type="primary", use_container_width=True):
            
            overall_progress = st.progress(0)
            status_box = st.empty()
            
            success_count = 0
            fail_count = 0
            
            for i, uploaded_file in enumerate(uploaded_files):
                
                status_box.info(f"Processing {uploaded_file.name}...")
                
                # Step 1: Save file temporarily
                temp_path = os.path.join("uploads", uploaded_file.name)
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                # Step 2: Calculate SHA-256 hash
                status_box.info(f"🔍 Calculating hash for {uploaded_file.name}...")
                sha256 = calculate_sha256(temp_path)
                
                # Step 3: Encrypt file
                status_box.info(f"🔒 Encrypting {uploaded_file.name}...")
                encrypted_path = encrypt_file(temp_path, encryption_key)
                
                # Step 4: Upload based on mode
                drive_result = {"success": False}
                mega_result = {"success": False}
                
                if backup_mode in ["Economy (1 cloud)", "Safe (2 clouds)", "Maximum (All clouds)"]:
                    status_box.info(f"☁️ Uploading to Google Drive...")
                    drive_result = upload_to_drive(encrypted_path)
                
                if backup_mode in ["Safe (2 clouds)", "Maximum (All clouds)"]:
                    if mega_email and mega_password:
                        status_box.info(f"☁️ Uploading to MEGA...")
                        from mega_uploader import upload_to_mega
                        mega_result = upload_to_mega(
                            encrypted_path,
                            mega_email,
                            mega_password
                        )
                
                # Step 5: Log the backup
                if drive_result["success"]:
                    log_backup(
                        uploaded_file.name,
                        uploaded_file.size,
                        sha256,
                        "Google Drive",
                        "Success",
                        True
                    )
                    success_count += 1
                else:
                    log_backup(
                        uploaded_file.name,
                        uploaded_file.size,
                        sha256,
                        "Google Drive",
                        "Failed",
                        True
                    )
                    fail_count += 1
                
                # Clean up temp files
                if os.path.exists(temp_path):
                    os.remove(temp_path)
                
                # Update progress
                overall_progress.progress((i + 1) / len(uploaded_files))
            
            # Show final results
            status_box.empty()
            col1, col2 = st.columns(2)
            with col1:
                st.success(f"✅ {success_count} file(s) backed up successfully!")
            with col2:
                if fail_count > 0:
                    st.error(f"❌ {fail_count} file(s) failed!")

# ═══════════════════════════════════════════
# TAB 2 — DASHBOARD
# ═══════════════════════════════════════════
with tab2:
    st.header("📊 Storage Dashboard")
    
    if st.button("🔄 Refresh Storage Info"):
        with st.spinner("Checking storage..."):
            drive_storage = get_drive_storage()
        
        if "error" not in drive_storage:
            st.subheader("☁️ Google Drive")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total", f"{drive_storage['total_gb']} GB")
            with col2:
                st.metric("Used", f"{drive_storage['used_gb']} GB")
            with col3:
                st.metric("Free", f"{drive_storage['free_gb']} GB")
        else:
            st.warning("Connect to Google Drive first by backing up a file!")

# ═══════════════════════════════════════════
# TAB 3 — AUDIT LOGS
# ═══════════════════════════════════════════
with tab3:
    st.header("📋 Backup Audit Logs")
    st.write("Complete history of all your backups:")
    
    logs = get_all_logs()
    
    if logs:
        df = pd.DataFrame(logs)
        st.dataframe(df, use_container_width=True)
        
        # Download logs button
        csv = df.to_csv(index=False)
        st.download_button(
            label="⬇️ Download Logs as CSV",
            data=csv,
            file_name="autovault_logs.csv",
            mime="text/csv"
        )
    else:
        st.info("No backups yet! Go to Backup Files tab to start!")