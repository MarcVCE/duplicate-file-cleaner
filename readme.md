# File Duplicate Finder (by Basename)

This Python script scans a folder (including its subfolders) to **detect files that share the same basename** (filename without the extension).  
If duplicates are found, it allows you to review them and optionally delete the largest one.

---

## 🚀 Features
- Recursively scans all subfolders in the chosen directory.  
- Detects files with the same **basename** (e.g., `document.txt` and `document.pdf` will be treated as duplicates).  
- Shows the full path and file size of each duplicate.  
- Interactive mode: choose whether to delete the **largest file** among duplicates.  

---

## 📦 Requirements
- Python 3.7+  
- Standard library only (`os`), no external dependencies required.  

---

## ⚡ Usage
1. Save the script as `duplicated.py`.  
2. Run it in your terminal:  
   ```bash
   python duplicated.py
