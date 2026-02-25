import os
import hashlib
import shutil

# 1. Known Malware Signatures Database (SHA-256 Hashes)
KNOWN_SIGNATURES = {
    "4d36ebf3eeb0c11f7c2394541ec591a27e02b740eb61453ab44fb2b6a7186a87": "Test_Virus_String",
    "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855": "Empty_File_Anomaly" 
}

# 2. Configuration
TARGET_DIR = "./test_folder"       
QUARANTINE_DIR = "./quarantine"    

def get_file_hash(filepath):
    """Generates a SHA-256 hash for a given file."""
    sha256_hash = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
        return sha256_hash.hexdigest()
    except Exception as e:
        print(f"[-] Error reading {filepath}: {e}")
        return None

def scan_and_quarantine(target_directory):
    """Scans directory, compares hashes, and quarantines matches."""
    print(f"Starting scan on directory: {target_directory}\n" + "-"*40)
    
    if not os.path.exists(QUARANTINE_DIR):
        os.makedirs(QUARANTINE_DIR)

    for root, dirs, files in os.walk(target_directory):
        for file in files:
            filepath = os.path.join(root, file)
            file_hash = get_file_hash(filepath)

            if file_hash in KNOWN_SIGNATURES:
                print(f"[!] MALWARE DETECTED: {filepath}")
                print(f"    Threat Name: {KNOWN_SIGNATURES[file_hash]}")
                print(f"    Hash: {file_hash}")
                
                try:
                    shutil.move(filepath, os.path.join(QUARANTINE_DIR, file))
                    print(f"    [+] Action: Moved to {QUARANTINE_DIR}\n")
                except Exception as e:
                    print(f"    [-] Action Failed: Could not quarantine. Error: {e}\n")
            else:
             print(f"[OK] Clean: {filepath}")

# THIS IS THE BLOCK THAT ACTUALLY RUNS THE CODE
if __name__ == "__main__":
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)
        print(f"Created dummy target directory: {TARGET_DIR}. Please add files to it to test.")
    else:
        scan_and_quarantine(TARGET_DIR)
        print("-" * 40 + "\nScan Complete.")