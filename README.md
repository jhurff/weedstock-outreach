# Weedstock Backlink Outreach System

**Persona:** Sheeba Key (hello@weedstock.com)

## Quick Start

```bash
cd ~/weedstock-outreach

# List target sites
python3 send_outreach.py --list

# Preview an outreach email
python3 send_outreach.py --site mjbizdaily --type guest_post --topic "Cannabis stock outlook Q2 2026" --preview

# Check outreach status
python3 send_outreach.py --status

# Scan a cannabis site for broken links
python3 find_broken_links.py https://cannabisbusinessdirectory.com --max 20

# Check HARO/Connectively for opportunities
python3 check_haro.py
```

## What This Does

### Guest Post Pitches
Sends professional guest post pitches to cannabis/finance publications:
- MJBizDaily
- Cannabis Business Times  
- Seeking Alpha
- Marijuana Moment
- Cannabis Wire

### Expert Commentary (HARO/Connectively)
Monitors for queries and alerts when cannabis/investing topics come up

### Broken Link Building
Scans cannabis sites for broken links that could be replaced with Weedstock content

## Manual Steps Required

**Guest post submissions require:**
1. Preview the email: `python3 send_outreach.py --site mjbizdaily --type guest_post --preview`
2. Copy the email content
3. Send from hello@weedstock.com (or configure SMTP)

**HARO/Connectively:**
1. Sign up at connectively.io
2. Add credentials to get notified of relevant queries
3. Respond quickly with expert commentary

## Target Sites

| Site | DA | Type | Contact |
|------|-----|------|---------|
| MJBizDaily | ~75 | Industry News | tips@mjbizdaily.com |
| Cannabis Business Times | ~60 | Industry News | editorial@cannabisbusinesstimes.com |
| Seeking Alpha | ~90 | Finance | pitches@seekingalpha.com |
| Marijuana Moment | ~70 | News | tips@marijuanamoment.net |
| Cannabis Wire | ~55 | News | tips@cannabiswire.com |

## Tracking

Outreach submissions are tracked in `submissions/status.json`

**Status flow:** sent → replied → published

## Cron Jobs (Coming Soon)

- Daily HARO check
- Weekly broken link scan
- Automated guest post follow-ups

## Files

```
weedstock-outreach/
├── README.md
├── send_outreach.py     # Send outreach emails
├── find_broken_links.py # Find broken links to replace
├── check_haro.py        # Monitor HARO/Connectively
├── templates/
│   ├── guest_post_pitch.txt
│   ├── expert_commentary.txt
│   └── broken_link_outreach.txt
└── submissions/
    └── status.json     # Tracking
```

## Tips

1. **Guest posts:** Offer genuine value, not just a link request
2. **Be patient:** Response time can be 1-4 weeks
3. **Follow up:** Send a polite follow-up after 1 week if no response
4. **Track everything:** Update status.json when you get responses
