import os
from cryptography.fernet import Fernet

def generate_key():
    """
    Generate a random AES encryption key
    This key is used to encrypt and decrypt files
    """
    return Fernet.generate_key()

def encrypt_file(file_path, key):
    """
    Encrypt a file using AES-256 encryption
    Input: original file
    Output: encrypted file saved in encrypted/ folder
    """
    fernet = Fernet(key)
    
    # Read original file
    with open(file_path, "rb") as f:
        original_data = f.read()
    
    # Encrypt the data
    encrypted_data = fernet.encrypt(original_data)
    
    # Save encrypted file
    filename = os.path.basename(file_path)
    encrypted_path = os.path.join("encrypted", filename + ".enc")
    
    with open(encrypted_path, "wb") as f:
        f.write(encrypted_data)
    
    return encrypted_path

def decrypt_file(encrypted_path, key, output_path):
    """
    Decrypt a file using the same key
    Input: encrypted file
    Output: original file restored
    """
    fernet = Fernet(key)
    
    # Read encrypted file
    with open(encrypted_path, "rb") as f:
        encrypted_data = f.read()
    
    # Decrypt the data
    original_data = fernet.decrypt(encrypted_data)
    
    # Save decrypted file
    with open(output_path, "wb") as f:
        f.write(original_data)
    
    return output_path