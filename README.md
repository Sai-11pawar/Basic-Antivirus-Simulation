# Basic Antivirus Simulation (Signature Scanner)

## Overview
This is a Python-based cybersecurity automation tool designed to simulate how signature-based antivirus engines detect and mitigate threats. The script scans a target directory, calculates cryptographic hashes (SHA-256) of the files, and compares them against a known malware signatures database.

## Features
* **Cryptographic Hashing:** Generates SHA-256 hashes for files of any size using chunked reading for memory efficiency.
* **Signature Detection:** Compares generated hashes against a hardcoded dictionary of malicious signatures.
* **Automated Quarantine:** Automatically isolates flagged files by moving them from the target directory into a secure `quarantine` folder.
* **File System Automation:** Utilizes Python's `os` and `shutil` libraries for seamless directory traversal and file manipulation.

## Practical Use Case
This project was built to understand the core fundamentals of malware detection, file integrity monitoring, and automated incident response in restricted environments.