# Usage Examples

This document provides practical examples for using the LinkedIn Job Scraper.

## Basic Examples

### Example 1: Single Job Search

**config/jobs.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Python Developer"
    location: "Remote"
    time_filter: "week"

max_jobs_per_search: 10

output:
  file_path: "data/jobs.json"
  append: false
```

**Run:**
```bash
python -m src.main
```

### Example 2: Multiple Job Searches

**config/jobs.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Software Engineer"
    location: "San Francisco, CA"
    time_filter: "24hr"
    experience_level: "mid_senior"
    remote_filter: "remote"
    
  - role: "Python Developer"
    location: "New York, NY"
    time_filter: "week"
    experience_level: "entry_level"
    
  - role: "Data Scientist"
    location: "Boston, MA"
    time_filter: "month"
    experience_level: "mid_senior"

max_jobs_per_search: 15

output:
  file_path: "data/jobs.json"
  append: false
```

**Run:**
```bash
python -m src.main
```

### Example 3: Remote-Only Jobs

**config/remote_jobs.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Full Stack Developer"
    location: "United States"
    time_filter: "week"
    remote_filter: "remote"
    
  - role: "Backend Engineer"
    location: "United States"
    time_filter: "week"
    remote_filter: "remote"
    
  - role: "Frontend Developer"
    location: "United States"
    time_filter: "week"
    remote_filter: "remote"

max_jobs_per_search: 20

output:
  file_path: "data/remote_jobs.json"
  append: false
```

**Run:**
```bash
python -m src.main --config config/remote_jobs.yaml
```

## Advanced Examples

### Example 4: Entry-Level Jobs for New Graduates

**config/entry_level.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Software Engineer"
    location: "San Francisco, CA"
    time_filter: "week"
    experience_level: "entry_level"
    
  - role: "Junior Developer"
    location: "Seattle, WA"
    time_filter: "week"
    experience_level: "entry_level"
    
  - role: "Associate Software Engineer"
    location: "Austin, TX"
    time_filter: "week"
    experience_level: "entry_level"

max_jobs_per_search: 25

output:
  file_path: "data/entry_level_jobs.json"
  append: false

browser:
  headless: false
  timeout: 30
```

**Run:**
```bash
python -m src.main --config config/entry_level.yaml
```

### Example 5: Senior/Executive Positions

**config/senior_roles.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Engineering Manager"
    location: "San Francisco, CA"
    time_filter: "month"
    experience_level: "director"
    
  - role: "VP of Engineering"
    location: "New York, NY"
    time_filter: "month"
    experience_level: "executive"
    
  - role: "CTO"
    location: "United States"
    time_filter: "month"
    experience_level: "executive"

max_jobs_per_search: 10

output:
  file_path: "data/senior_roles.json"
  append: false
```

**Run:**
```bash
python -m src.main --config config/senior_roles.yaml
```

### Example 6: Specific Tech Stack

**config/tech_stack.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "React Developer"
    location: "Remote"
    time_filter: "week"
    remote_filter: "remote"
    
  - role: "Node.js Engineer"
    location: "Remote"
    time_filter: "week"
    remote_filter: "remote"
    
  - role: "TypeScript Developer"
    location: "Remote"
    time_filter: "week"
    remote_filter: "remote"

max_jobs_per_search: 15

output:
  file_path: "data/tech_stack_jobs.json"
  append: false
```

**Run:**
```bash
python -m src.main --config config/tech_stack.yaml
```

### Example 7: Append Mode (Daily Updates)

**config/daily_update.yaml:**
```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Software Engineer"
    location: "San Francisco, CA"
    time_filter: "24hr"
    experience_level: "mid_senior"

max_jobs_per_search: 10

output:
  file_path: "data/daily_jobs.json"
  append: true  # Append to existing file

browser:
  headless: true  # Run in background
  timeout: 30
```

**Run (can be scheduled daily):**
```bash
python -m src.main --config config/daily_update.yaml
```

## Environment Configurations

### Development (Visible Browser)

**.env:**
```env
LI_AT=your_token_here
OPENAI_API_KEY=your_key_here
HEADLESS=false
```

### Production (Headless)

**.env:**
```env
LI_AT=your_token_here
OPENAI_API_KEY=your_key_here
HEADLESS=true
```

## Scheduled Runs

### Using Cron (Linux/macOS)

Add to crontab (`crontab -e`):

```bash
# Run every day at 9 AM
0 9 * * * cd /path/to/browser_use_trial && python -m src.main --config config/daily_update.yaml

# Run every Monday at 8 AM
0 8 * * 1 cd /path/to/browser_use_trial && python -m src.main --config config/weekly_update.yaml
```

### Using Task Scheduler (Windows)

Create a batch file `run_scraper.bat`:

```batch
@echo off
cd C:\path\to\browser_use_trial
python -m src.main --config config\daily_update.yaml
```

Schedule it in Task Scheduler to run daily.

## Processing Results

### Python Script to Analyze Results

**analyze_jobs.py:**
```python
import json
from collections import Counter

# Load jobs
with open('data/jobs.json', 'r') as f:
    jobs = json.load(f)

print(f"Total jobs: {len(jobs)}")

# Count by company
companies = Counter(job['company'] for job in jobs)
print("\nTop 10 Companies:")
for company, count in companies.most_common(10):
    print(f"  {company}: {count}")

# Count by location
locations = Counter(job['location'] for job in jobs)
print("\nTop 10 Locations:")
for location, count in locations.most_common(10):
    print(f"  {location}: {count}")

# Filter remote jobs
remote_jobs = [job for job in jobs if 'remote' in job['location'].lower()]
print(f"\nRemote jobs: {len(remote_jobs)}")
```

### Export to CSV

**export_to_csv.py:**
```python
import json
import csv

# Load jobs
with open('data/jobs.json', 'r') as f:
    jobs = json.load(f)

# Export to CSV
with open('data/jobs.csv', 'w', newline='', encoding='utf-8') as f:
    if jobs:
        writer = csv.DictWriter(f, fieldnames=['title', 'company', 'location', 'posted_date', 'job_url'])
        writer.writeheader()
        for job in jobs:
            writer.writerow({
                'title': job['title'],
                'company': job['company'],
                'location': job['location'],
                'posted_date': job['posted_date'],
                'job_url': job['job_url']
            })

print(f"Exported {len(jobs)} jobs to data/jobs.csv")
```

## Integration Examples

### Send Email Notification

**send_notification.py:**
```python
import json
import smtplib
from email.mime.text import MIMEText

# Load jobs
with open('data/jobs.json', 'r') as f:
    jobs = json.load(f)

# Create email
subject = f"LinkedIn Job Scraper: {len(jobs)} jobs found"
body = f"Found {len(jobs)} jobs matching your criteria.\n\n"
body += "Top jobs:\n"
for job in jobs[:5]:
    body += f"- {job['title']} at {job['company']}\n"

msg = MIMEText(body)
msg['Subject'] = subject
msg['From'] = 'scraper@example.com'
msg['To'] = 'you@example.com'

# Send email (configure your SMTP server)
# with smtplib.SMTP('smtp.gmail.com', 587) as server:
#     server.starttls()
#     server.login('your_email', 'your_password')
#     server.send_message(msg)

print("Email sent!")
```

### Post to Slack

**post_to_slack.py:**
```python
import json
import requests

# Load jobs
with open('data/jobs.json', 'r') as f:
    jobs = json.load(f)

# Post to Slack webhook
webhook_url = "https://hooks.slack.com/services/YOUR/WEBHOOK/URL"

message = {
    "text": f"🔍 Found {len(jobs)} new jobs on LinkedIn!",
    "attachments": [
        {
            "title": job['title'],
            "text": f"{job['company']} - {job['location']}",
            "color": "good",
            "actions": [
                {
                    "type": "button",
                    "text": "View Job",
                    "url": job['job_url']
                }
            ]
        }
        for job in jobs[:5]  # First 5 jobs
    ]
}

response = requests.post(webhook_url, json=message)
print(f"Posted to Slack: {response.status_code}")
```

## Tips & Best Practices

1. **Start Small**: Test with 1-2 searches and `max_jobs_per_search: 5`
2. **Use Headless=false**: Initially run with visible browser to debug
3. **Check Tokens**: Verify your `li_at` token is fresh and valid
4. **Rate Limiting**: Don't run too frequently (max 2-3 times per day)
5. **Backup Data**: Keep backups of your JSON files
6. **Monitor Logs**: Use `--verbose` to see detailed operation logs
7. **Test Filters**: Experiment with different filter combinations
8. **Validate Output**: Always check the JSON output for quality

## Common Use Cases

### Job Seeker
- Daily scrape of target roles in preferred locations
- Track new postings in specific companies
- Monitor remote opportunities

### Recruiter
- Track competitor job postings
- Monitor market demand for specific skills
- Identify hiring trends by location/company

### Market Researcher
- Analyze job market trends
- Track salary ranges (if available)
- Study company hiring patterns

### Career Coach
- Help clients find opportunities
- Track industry trends
- Identify skill requirements

---

For more information, see [README.md](README.md) and [QUICKSTART.md](QUICKSTART.md)


