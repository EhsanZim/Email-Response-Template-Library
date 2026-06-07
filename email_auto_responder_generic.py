"""
Email Auto-Responder Script
Author: Your Name — Your Company
Description: Reads a CSV of clients and sends templated email responses
             based on the email type (missing_documents, submission_confirmation, etc.)
"""

import csv
import smtplib
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# ─────────────────────────────────────────────
# CONFIGURATION — Fill in your details here
# ─────────────────────────────────────────────

SENDER_EMAIL = "your.email@gmail.com"       # Your Gmail address
SENDER_NAME  = "Your Name | Your Company"
APP_PASSWORD = "your_app_password_here"     # Gmail App Password (not your regular password)
                                            # Get it from: myaccount.google.com → Security → App Passwords

CSV_FILE     = "clients.csv"               # Path to your CSV file
DELAY_SECONDS = 3                          # Pause between emails (avoids spam filters)
DRY_RUN      = True                        # Set to False to actually send emails
                                           # Keep True to just preview in terminal first

# ─────────────────────────────────────────────
# EMAIL TEMPLATES
# ─────────────────────────────────────────────

TEMPLATES = {

    "onboarding": {
        "subject": "Welcome to Your Company — Your Application Journey Begins",
        "body": """Dear {name},

Thank you for choosing Your Company for your immigration needs. We are delighted to welcome you as our client.

Your application file has been created and assigned the reference number {application_id}. Our team will be your dedicated point of contact throughout the entire process.

Here is what happens next:
1. Our team will review your initial documents within 2 business days.
2. We will send you a personalised document checklist.
3. You will be assigned a case manager who will guide you step by step.

Should you have any questions in the meantime, please do not hesitate to reply to this email.

Warm regards,
{sender_name}
Client Management Department
Your Company"""
    },

    "missing_documents": {
        "subject": "Action Required — Missing Documents for Your Application [{application_id}]",
        "body": """Dear {name},

I hope this message finds you well.

We have reviewed your application file (Reference: {application_id}) and noticed that some required documents are still outstanding. To avoid any delays in processing, we kindly request that you submit the following at your earliest convenience:

  • [Document 1 — e.g., Bank Statement (last 6 months)]
  • [Document 2 — e.g., Employment Certificate]
  • [Document 3 — e.g., Passport Copy (all pages)]

Please send the documents as clear scanned copies (PDF preferred) by replying to this email or through your client portal.

If you have already submitted any of the above, please disregard this notice and accept our apologies for any inconvenience.

Should you require assistance obtaining any of these documents, our team is happy to guide you.

Best regards,
{sender_name}
Client Management Department
Your Company"""
    },

    "submission_confirmation": {
        "subject": "Submission Confirmed — Application [{application_id}] Has Been Lodged",
        "body": """Dear {name},

We are pleased to inform you that your visa application (Reference: {application_id}) has been successfully submitted to the relevant authority.

What happens next:
  • Processing times vary depending on the destination country and current volumes.
  • You will receive an acknowledgement directly from the visa office.
  • Our team will monitor the status and keep you updated on any developments.

Please note: Processing times are determined by the embassy or visa authority and are outside our control. We will notify you promptly of any updates received.

In the meantime, please ensure your passport remains valid and avoid making any non-refundable travel bookings until a decision is received.

If you have any questions, we are here to help.

Warm regards,
{sender_name}
Client Management Department
Your Company"""
    },

    "approval": {
        "subject": "Congratulations! Your Visa Has Been Approved [{application_id}]",
        "body": """Dear {name},

We are absolutely delighted to share the wonderful news — your visa application (Reference: {application_id}) has been APPROVED!

Next steps:
  • Please collect your passport / visa label from our office or check your email for e-visa instructions.
  • Review the visa conditions carefully (validity, entry type, permitted duration of stay).
  • Ensure you enter before the visa validity date.

Important reminders:
  • Always carry a copy of your visa and supporting documents when travelling.
  • Comply with all conditions attached to your visa.

It has been a pleasure assisting you through this journey. We wish you a smooth and memorable trip.

Should you require any further immigration assistance in the future, Your Company is always here for you.

With warm regards,
{sender_name}
Client Management Department
Your Company"""
    },

    "refusal": {
        "subject": "Important Update Regarding Your Application [{application_id}]",
        "body": """Dear {name},

I am writing to inform you of an important update regarding your visa application (Reference: {application_id}).

We regret to inform you that the visa authority has not approved your application at this time.

Please understand that refusal decisions are made solely by the embassy or visa authority and do not reflect a permanent barrier to future applications.

Our recommended next steps:
  1. Request a detailed refusal letter from our office (if not already issued).
  2. Schedule a review consultation with our team to assess the reason for refusal.
  3. Explore reapplication options or alternative visa pathways.

We strongly encourage you not to be disheartened. Many applicants successfully obtain visas after addressing the concerns raised in an initial refusal.

Our team remains fully committed to supporting you through the next steps. Please reply to this email or call our office to arrange a consultation at your earliest convenience.

With sincere regards,
{sender_name}
Client Management Department
Your Company"""
    },
}

# ─────────────────────────────────────────────
# CORE FUNCTIONS
# ─────────────────────────────────────────────

def load_clients(csv_file):
    """Read client list from CSV file."""
    clients = []
    with open(csv_file, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            clients.append(row)
    return clients


def build_email(client, sender_email, sender_name):
    """Build the email message for a client."""
    email_type = client.get("type", "").strip().lower()

    if email_type not in TEMPLATES:
        print(f"  [SKIP] Unknown email type '{email_type}' for {client['name']}. Skipping.")
        return None

    template = TEMPLATES[email_type]

    subject = template["subject"].format(
        name=client["name"],
        application_id=client["application_id"],
        sender_name=sender_name
    )

    body = template["body"].format(
        name=client["name"],
        application_id=client["application_id"],
        sender_name=sender_name
    )

    msg = MIMEMultipart()
    msg["From"]    = f"{sender_name} <{sender_email}>"
    msg["To"]      = client["email"]
    msg["Subject"] = subject
    msg.attach(MIMEText(body, "plain"))

    return msg, subject, body


def send_emails(clients, dry_run=True):
    """Send emails to all clients in the list."""

    if dry_run:
        print("\n" + "="*60)
        print("DRY RUN MODE — No emails will actually be sent.")
        print("Set DRY_RUN = False in config to send real emails.")
        print("="*60 + "\n")
    else:
        print("\nConnecting to Gmail SMTP server...")
        server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
        server.login(SENDER_EMAIL, APP_PASSWORD)
        print("Connected successfully.\n")

    success_count = 0
    skip_count    = 0

    for client in clients:
        print(f"Processing: {client['name']} <{client['email']}> — Type: {client['type']}")

        result = build_email(client, SENDER_EMAIL, SENDER_NAME)

        if result is None:
            skip_count += 1
            continue

        msg, subject, body = result

        if dry_run:
            print(f"  [PREVIEW] Subject: {subject}")
            print(f"  [PREVIEW] Body snippet: {body[:80].strip()}...")
            print()
        else:
            try:
                server.sendmail(SENDER_EMAIL, client["email"], msg.as_string())
                print(f"  [SENT] Email sent to {client['email']}")
                time.sleep(DELAY_SECONDS)
            except Exception as e:
                print(f"  [ERROR] Failed to send to {client['email']}: {e}")
                skip_count += 1
                continue

        success_count += 1

    if not dry_run:
        server.quit()

    print("\n" + "="*60)
    print(f"Done. Processed: {success_count} | Skipped: {skip_count}")
    print("="*60)


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    print("Email Auto-Responder — Your Company")
    print("Loading client list...")

    clients = load_clients(CSV_FILE)
    print(f"Found {len(clients)} clients in {CSV_FILE}.\n")

    send_emails(clients, dry_run=DRY_RUN)
