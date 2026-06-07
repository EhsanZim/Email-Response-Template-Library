# Email Auto-Responder Script

A simple Python script that reads a CSV list of clients and sends professionally written, templated email responses based on the type of communication required.

Built from real-world immigration and client management workflows at a cross-border immigration consultancy.

---

## What is this?

This script automates repetitive client email communication — a common time-consuming task in documentation-heavy roles. Instead of manually writing and sending individual emails, you maintain a CSV file of clients and run the script to dispatch the right email to each person.

---

## What's included?

| File | Description |
|---|---|
| `email_auto_responder.py` | Main Python script |
| `clients.csv` | Sample client list (input file) |
| `README.md` | This file |

---

## Email Templates Included

| Type | Use Case |
|---|---|
| `onboarding` | Welcome email for new clients |
| `missing_documents` | Requesting outstanding documents |
| `submission_confirmation` | Confirming application has been lodged |
| `approval` | Visa approval notification |
| `refusal` | Visa refusal communication |

---

## How to use?

### 1. Install Python
Python 3.x required. Download from [python.org](https://python.org) if not installed.
No additional libraries needed — uses Python's built-in `smtplib` and `csv` modules.

### 2. Set up Gmail App Password
Google requires an **App Password** (not your regular Gmail password) for SMTP access.

Steps:
1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Security → 2-Step Verification → App Passwords
3. Generate a password for "Mail"
4. Paste it into the script's `APP_PASSWORD` field

### 3. Edit the config section in the script
```python
SENDER_EMAIL = "your.email@gmail.com"
SENDER_NAME  = "Ehsan Zim"
APP_PASSWORD = "your_app_password_here"
CSV_FILE     = "clients.csv"
DRY_RUN      = True   # Change to False when ready to send
```

### 4. Prepare your clients.csv
```
name,email,type,application_id
John Smith,john@example.com,missing_documents,APP-2024-001
Sarah Ahmed,sarah@example.com,approval,APP-2024-002
```

**Valid type values:** `onboarding`, `missing_documents`, `submission_confirmation`, `approval`, `refusal`

### 5. Run the script
```bash
python email_auto_responder.py
```

With `DRY_RUN = True`, the script will preview all emails in the terminal without sending anything.
Set `DRY_RUN = False` to send real emails.

---

## Who is this for?

- Immigration consultants managing high volumes of client communication
- HR and documentation professionals handling repetitive email workflows
- Anyone wanting to automate professional email outreach using Python

---

## Skills demonstrated

- Python scripting (file I/O, CSV parsing, SMTP email)
- Professional email writing for immigration and client management contexts
- Workflow automation for documentation-heavy roles
- Clean, readable, well-commented code structure

---

*Built by [Ehsan Zim](https://github.com/EhsanZim) — Client Management | Documentation | Immigration Consultant*
*[github.com/EhsanZim](https://github.com/EhsanZim)*
