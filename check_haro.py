#!/usr/bin/env python3
"""
HARO/Connectively Monitor for Weedstock
Monitors for cannabis/investing related queries and alerts
"""

import requests
import json
import re
from datetime import datetime, timedelta
from pathlib import Path

# Configuration
ALERT_FILE = Path(__file__).parent / "submissions" / "haro_alerts.json"
WEEDSTOCK_KEYWORDS = [
    "cannabis", "marijuana", "pot stock", "MSO", 
    "Curaleaf", "Green Thumb", "Canopy Growth", "Organigram",
    "trading", "investing", "stock market", "finance",
    "rescheduling", "federal marijuana", "cannabis banking"
]

def load_alerts():
    """Load existing alerts"""
    if ALERT_FILE.exists():
        with open(ALERT_FILE, 'r') as f:
            return json.load(f)
    return {"alerts": [], "last_check": None}

def save_alerts(data):
    """Save alerts"""
    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(ALERT_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def is_relevant(query_title, query_body):
    """Check if query is relevant to Weedstock"""
    text = (query_title + " " + query_body).lower()
    for keyword in WEEDSTOCK_KEYWORDS:
        if keyword.lower() in text:
            return True
    return False

def fetch_haro_feed():
    """Fetch HARO queries (mock - actual API requires auth)"""
    # HARO no longer public - now Connectively
    # This is a placeholder for monitoring
    print("Note: HARO is now Connectively (connectively.io)")
    print("Automated monitoring requires login access")
    print("For now, manual monitoring recommended at:")
    print("  https://connectively.io/browse/queries")
    return []

def check_connectively():
    """Check Connectively for cannabis queries"""
    # Connectively requires authentication
    # For now, this would need credentials to access
    print("Connectively monitoring requires manual setup")
    print("Sign up at: https://connectively.io")
    print("Once signed up, add to ~/.config/yamaha-ecu-tool/credentials.json:")
    print('{"connectively_email": "your@email.com"}')
    return []

def create_alert(query):
    """Create an alert for a relevant query"""
    return {
        "id": query.get("id", ""),
        "title": query.get("title", ""),
        "query": query.get("query", ""),
        "source": query.get("source", ""),
        "date": datetime.now().isoformat(),
        "status": "new"
    }

def main():
    print("=== Weedstock HARO/Connectively Monitor ===\n")
    
    alerts = load_alerts()
    print(f"Last check: {alerts.get('last_check', 'Never')}")
    print(f"Total alerts: {len(alerts.get('alerts', []))}")
    
    # Check for new queries
    print("\nChecking for cannabis/investing queries...")
    
    # This would need Connectively API access
    # For now, just show status
    new_queries = fetch_haro_feed()
    
    for query in new_queries:
        if is_relevant(query.get("title", ""), query.get("query", "")):
            alert = create_alert(query)
            alerts["alerts"].append(alert)
    
    alerts["last_check"] = datetime.now().isoformat()
    save_alerts(alerts)
    
    if alerts["alerts"]:
        print(f"\nNew alerts found: {len([a for a in alerts['alerts'] if a['status'] == 'new'])}")
        for alert in alerts["alerts"][-5:]:
            print(f"\n[{alert['status']}] {alert['title']}")
            print(f"  {alert['query'][:100]}...")

if __name__ == "__main__":
    main()
