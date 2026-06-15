import os
import requests
import json

def upload_to_mega(file_path, email, password):
    """
    Upload a file to MEGA cloud storage
    Uses MEGA's API through requests
    """
    try:
        from mega import Mega
        
        # Login to MEGA
        mega = Mega()
        m = mega.login(email, password)
        
        # Find or create AutoVault folder
        folder = m.find("AutoVault Backups")
        if not folder:
            m.create_folder("AutoVault Backups")
            folder = m.find("AutoVault Backups")
        
        # Upload file
        filename = os.path.basename(file_path)
        m.upload(file_path, folder[0] if folder else None)
        
        print(f"✅ Uploaded to MEGA: {filename}")
        return {
            "success": True,
            "message": f"{filename} uploaded to MEGA successfully!"
        }
        
    except Exception as e:
        print(f"❌ MEGA upload failed: {e}")
        return {
            "success": False,
            "error": str(e)
        }

def get_mega_storage(email, password):
    """
    Check available storage on MEGA
    Returns used and total storage
    """
    try:
        from mega import Mega
        mega = Mega()
        m = mega.login(email, password)
        
        quota = m.get_quota()
        total = m.get_storage_space()
        
        return {
            "total_gb": round(total['total'] / (1024**3), 2),
            "used_gb": round(total['used'] / (1024**3), 2),
            "free_gb": round(total['free'] / (1024**3), 2)
        }
    except Exception as e:
        return {"error": str(e)}