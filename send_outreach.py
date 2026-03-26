#!/usr/bin/env python3
"""
Weedstock Outreach Automation
Sends outreach emails for backlink building
"""

import json
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
from pathlib import Path

# Configuration
SENDER_EMAIL = "hello@weedstock.com"
SENDER_NAME = "Sheeba Key"
TEMPLATE_DIR = Path(__file__).parent / "templates"
SUBMISSIONS_DIR = Path(__file__).parent / "submissions"
TRACKING_FILE = SUBMISSIONS_DIR / "status.json"

# Target sites
TARGETS = {
    "mjbizdaily": {
        "name": "MJBizDaily",
        "contact": "tips@mjbizdaily.com",
        "type": "guest_post",
        "topics": ["cannabis stock analysis", "MSO earnings", "rescheduling impact", "cannabis investment"]
    },
    "cannabis_business_times": {
        "name": "Cannabis Business Times",
        "contact": "editorial@cannabisbusinesstimes.com",
        "type": "guest_post", 
        "topics": ["cultivation economics", "cannabis business strategy", "industry trends"]
    },
    "seeking_alpha": {
        "name": "Seeking Alpha",
        "contact": "pitches@seekingalpha.com",
        "type": "article",
        "topics": ["CURLF earnings", "GTBIF analysis", "cannabis sector outlook", "OGI stock"]
    },
    "marijuana_moment": {
        "name": "Marijuana Moment",
        "contact": "tips@marijuanamoment.net",
        "type": "expert_commentary",
        "topics": ["cannabis policy", "investor sentiment", "stock market impact"]
    },
    "cannabis_wire": {
        "name": "Cannabis Wire",
        "contact": "tips@cannabiswire.com",
        "type": "guest_post",
        "topics": ["state cannabis markets", "regulatory changes", "business strategy"]
    }
}

def load_tracking():
    """Load outreach tracking data"""
    if TRACKING_FILE.exists():
        with open(TRACKING_FILE, 'r') as f:
            return json.load(f)
    return {"submissions": [], "stats": {"sent": 0, "replies": 0, "published": 0}}

def save_tracking(data):
    """Save outreach tracking data"""
    SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)
    with open(TRACKING_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def load_template(template_name):
    """Load an email template"""
    template_path = TEMPLATE_DIR / f"{template_name}.txt"
    if template_path.exists():
        with open(template_path, 'r') as f:
            return f.read()
    return None

def create_email(template_name, target_key, custom_data=None):
    """Create email from template"""
    template = load_template(template_name)
    if not template:
        return None
    
    target = TARGETS.get(target_key, {})
    data = {
        "publication": target.get("name", ""),
        "contact": target.get("contact", ""),
        **(custom_data or {})
    }
    
    # Replace placeholders
    email = template
    for key, value in data.items():
        email = email.replace(f"[{key.upper()}]", str(value))
    
    return email

def record_submission(target_key, subject, status="sent"):
    """Record an outreach submission"""
    data = load_tracking()
    submission = {
        "id": len(data["submissions"]) + 1,
        "date": datetime.now().isoformat(),
        "target": target_key,
        "target_name": TARGETS[target_key]["name"],
        "subject": subject,
        "status": status
    }
    data["submissions"].append(submission)
    data["stats"]["sent"] += 1
    save_tracking(data)
    return submission

def show_status():
    """Show outreach status"""
    data = load_tracking()
    print("\n=== Weedstock Outreach Status ===\n")
    print(f"Total Sent: {data['stats']['sent']}")
    print(f"Replies: {data['stats']['replies']}")
    print(f"Published: {data['stats']['published']}")
    print(f"\nRecent Submissions:")
    for sub in data["submissions"][-10:]:
        print(f"  [{sub['status']}] {sub['date'][:10]} - {sub['target_name']}: {sub['subject'][:50]}...")

def list_targets():
    """List all target sites"""
    print("\n=== Outreach Targets ===\n")
    for key, target in TARGETS.items():
        print(f"{key}:")
        print(f"  Name: {target['name']}")
        print(f"  Contact: {target['contact']}")
        print(f"  Type: {target['type']}")
        print(f"  Topics: {', '.join(target['topics'])}")
        print()

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Weedstock Outreach Tool")
    parser.add_argument("--status", action="store_true", help="Show outreach status")
    parser.add_argument("--list", action="store_true", help="List target sites")
    parser.add_argument("--type", help="Outreach type (guest_post, expert_commentary)")
    parser.add_argument("--site", help="Target site key")
    parser.add_argument("--topic", help="Specific topic for this outreach")
    parser.add_argument("--preview", action="store_true", help="Preview email without sending")
    
    args = parser.parse_args()
    
    if args.status:
        show_status()
    elif args.list:
        list_targets()
    elif args.site and args.type:
        target = TARGETS.get(args.site)
        if not target:
            print(f"Unknown site: {args.site}")
            print("Use --list to see available sites")
            return
        
        template_map = {
            "guest_post": "guest_post_pitch",
            "expert_commentary": "expert_commentary",
            "broken_link": "broken_link_outreach"
        }
        
        template = template_map.get(args.type)
        if not template:
            print(f"Unknown type: {args.type}")
            return
        
        custom_data = {"topic": args.topic} if args.topic else {}
        email = create_email(template, args.site, custom_data)
        
        if args.preview:
            print("\n=== Email Preview ===\n")
            print(email)
        else:
            print(f"\n📧 Would send to {target['name']} ({target['contact']})")
            print(f"Template: {template}")
            print(f"\nUse --preview to see email content")
            print("Note: Email sending requires SMTP configuration")
            
            # Record as if sent (manual sending for now)
            subject = email.split('\n')[0].replace('Subject: ', '')
            record_submission(args.site, subject)
            print("\n✅ Recorded in tracking (manual send required)")
    else:
        parser.print_help()
        print("\nExamples:")
        print("  python3 send_outreach.py --list")
        print("  python3 send_outreach.py --status")
        print("  python3 send_outreach.py --site mjbizdaily --type guest_post --topic 'Cannabis stock outlook 2026' --preview")

if __name__ == "__main__":
    main()
