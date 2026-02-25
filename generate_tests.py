import os

# Define the target directory
TARGET_DIR = "./test_folder"

def create_test_files():
    # 1. Create the test folder if it doesn't exist
    if not os.path.exists(TARGET_DIR):
        os.makedirs(TARGET_DIR)
        print(f"[+] Created directory: {TARGET_DIR}")

    # 2. Create the first malicious file (Matches 'Test_Virus_String' hash)
    bad_file_path = os.path.join(TARGET_DIR, "bad_file.txt")
    with open(bad_file_path, "w") as f:
        # Writing the exact string that generates the known hash
        f.write("malware_test") 
    print(f"[+] Created malicious file: {bad_file_path}")

    # 3. Create the second malicious file (Matches 'Empty_File_Anomaly' hash)
    empty_bad_file_path = os.path.join(TARGET_DIR, "empty_bad.txt")
    with open(empty_bad_file_path, "w") as f:
        pass # Writing nothing creates a 0-byte file
    print(f"[+] Created empty malicious file: {empty_bad_file_path}")

    # 4. Create a safe, normal file
    clean_file_path = os.path.join(TARGET_DIR, "safe_file.txt")
    with open(clean_file_path, "w") as f:
        f.write("This is a regular text file. The antivirus should ignore it.")
    print(f"[+] Created clean file: {clean_file_path}")

if __name__ == "__main__":
    print("Setting up test environment...")
    create_test_files()
    print("-" * 40)
    print("Setup complete. You can now run av_simulation.py")