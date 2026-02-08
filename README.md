# Password Strength Analyzer

## 📌 Project Overview
The **Password Strength Analyzer** is a Python-based command-line tool designed to evaluate the strength of passwords based on industry-standard complexity rules. It provides real-time feedback, scoring, and actionable advice to help users create stronger, more secure passwords.

> **⚠ ETHICAL & SECURITY DISCLAIMER**
> This tool is strictly for **educational and defensive security purposes**.
> - It **NEVER** stores, logs, or transmits passwords.
> - Password evaluation happens entirely in **memory**.
> - Do not use this tool to verify compromised credentials on public systems.

## 🚀 Features
- **Real-time Strength Scoring**: Calculates a score (0-5) based on length and character variety.
- **Detailed Feedback**: Lists exactly which criteria are met and which are missing.
- **Visual Strength Bar**: ASCII-based progress bar for instant visual feedback.
- **Secure Input**: Uses `getpass` to mask password input for privacy.
- **Educational Tips**: Provides cybersecurity best practices for password management.

## 📂 Project Structure
```
password-complexity-checker/
│
├── src/
│   ├── __init__.py
│   ├── password_checker.py   # Core logic for evaluation
│
├── assets/
│   └── screenshots/          # (Placeholders for demo images)
│
├── main.py                   # Main CLI entry point
├── requirements.txt          # Dependency list (Standard Lib only)
├── .gitignore                # Git configuration
└── README.md                 # Project documentation
```

## 🛠 Installation
1. **Clone the repository**:
   ```bash
   git clone https://github.com/purvik-n/password-complexity-checker.git
   cd password-complexity-checker
   ```

2. **Verify Python is installed**:
   ```bash
   python --version
   ```
   *Requires Python 3.x*

## 💻 How to Run
Execute the main script from the terminal:
```bash
python main.py
```

## 📝 Usage Example
```text
=======================================================
  ____                                          _ 
 |  _ \ __ _ ___ _____      _____  _ __      __| |
 ...
  S T R E N G T H   A N A L Y Z E R   (C L I)
=======================================================

    Enter the password to analyze (input is masked):
    Password: 

    Analysis Complete! ✅                          

    STRENGTH: STRONG
    SCORE:    5 / 5
    LEVEL:    [█████]

    [CRITERIA MET]
    ✔ Length is at least 8 characters.
    ✔ Contains uppercase letters.
    ✔ Contains lowercase letters.
    ✔ Contains numbers.
    ✔ Contains special characters.

    [IMPROVEMENTS NEEDED]
    ✔ No improvements needed! Good job.
```

## 🧠 How It Works
The analyzer checks for:
1. **Length**: >= 8 characters.
2. **Uppercase**: Contains A-Z.
3. **Lowercase**: Contains a-z.
4. **Numbers**: Contains 0-9.
5. **Special Chars**: Contains symbols (!@#$...).

Each criterion adds 1 point to the score.
- **0-2**: Weak
- **3-4**: Medium
- **5**: Strong

## 🛡 Future Improvements
- [ ] Add support for checking common password lists (e.g., rockyou.txt).
- [ ] Calculate entropy bits for more scientific strength measurement.
- [ ] GUI version using Tkinter or PyQt.

---
*Created by Purvik N Gowda - 2026*
