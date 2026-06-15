import hashlib

def calculate_sha256(file_path):
    """
    Calculate SHA-256 hash of a file
    This creates a unique fingerprint for the file
    """
    sha256 = hashlib.sha256()
    
    with open(file_path, "rb") as f:
        # Read file in chunks to handle large files
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    
    return sha256.hexdigest()