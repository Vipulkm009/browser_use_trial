# LinkedIn Job Scraper with Browser-Use

A Python-based web scraper that uses Browser-Use and Playwright to automatically scrape recent job openings from LinkedIn using authenticated sessions.

## Features

- 🔐 Authenticated LinkedIn access using `li_at` token
- 🤖 AI-powered navigation using Browser-Use
- 🖱️ **UI-based navigation** - Interacts with LinkedIn like a human
- 👤 **Human-like behavior** - Random typing speed, occasional typos, mouse movement
- 🛡️ **Malenia Stealth** - Advanced anti-detection from undetected-playwright
- 📋 YAML-based configuration for multiple job searches
- 🎯 Customizable filters (location, experience level, remote/on-site)
- 💾 JSON output with structured job data
- 🕵️ Enterprise-grade triple-layer stealth

## Prerequisites

- Python 3.8+
- LinkedIn account with valid `li_at` token
- OpenAI API key (for Browser-Use agent)

## Installation

### Quick Setup (Recommended)

Run the automated setup script:
```bash
./setup.sh
```

This will:
- Create a virtual environment (`.venv`)
- Install all Python dependencies
- Install Playwright browsers
- Set up configuration files

### Manual Setup

1. Clone this repository or navigate to the project directory

2. Create and activate virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install Playwright browsers:
```bash
playwright install chromium
```

5. Set up environment variables:
```bash
cp env.example .env
```

Edit `.env` and add your credentials:
- `LI_AT`: Your LinkedIn authentication token
- `OPENAI_API_KEY`: Your OpenAI API key
- `LI_A`: (Optional) LinkedIn A token for recruiter accounts

### Getting Your LinkedIn Token

1. Log into LinkedIn in your browser
2. Open Developer Tools (F12)
3. Go to Application/Storage → Cookies → https://www.linkedin.com
4. Find and copy the value of `li_at` cookie

## Configuration

1. Copy the sample configuration:
```bash
cp config/jobs.sample.yaml config/jobs.yaml
```

2. Edit `config/jobs.yaml` to customize your job searches:

```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Software Engineer"
    location: "San Francisco, CA"
    time_filter: "week"
    experience_level: "mid_senior"
    remote_filter: "remote"

max_jobs_per_search: 10

output:
  file_path: "data/jobs.json"
  append: false
```

### Configuration Options

**Platform Types:**
- `LINKEDIN_REGULAR`: Standard LinkedIn account
- `LINKEDIN_RECRUITER_CORPORATE`: LinkedIn Recruiter Corporate account
- `LINKEDIN_RECRUITER_LITE`: LinkedIn Recruiter Lite account

**Time Filters:**
- `24hr`: Past 24 hours
- `week`: Past week
- `month`: Past month

**Experience Levels:**
- `internship`, `entry_level`, `associate`, `mid_senior`, `director`, `executive`

**Remote Filters:**
- `on_site`, `remote`, `hybrid`

## Usage

First, activate the virtual environment:

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

Run the scraper:

```bash
python -m src.main
```

Or specify a custom config file:

```bash
python -m src.main --config path/to/config.yaml
```

With verbose logging:

```bash
python -m src.main --verbose
```

## How It Works

### UI Navigation Approach

The scraper uses **UI-based navigation** to interact with LinkedIn naturally:

1. **Navigate to Jobs Page**: Opens `https://www.linkedin.com/jobs/`
2. **Fill Search Form**: Types job title and location with human-like behavior
3. **Submit Search**: Clicks the search button (or presses Enter)
4. **Apply Filters**: Uses LinkedIn's filter UI for date, experience, remote options
5. **Extract Jobs**: Scrapes results using AI agent + fallback selectors
6. **Save Data**: Stores structured JSON output

### Human-Like Behavior

To avoid detection, the scraper mimics human behavior:
- **Variable typing speed** (50-200ms per character)
- **Occasional typos** (3% chance) with corrections
- **Random pauses** between actions
- **Mouse movement** before clicks
- **Thinking delays** during form filling

### Advanced Stealth

Uses **Malenia from undetected-playwright** for enterprise-grade anti-detection:
- Removes automation signatures from the browser
- Bypasses common bot detection methods
- Randomizes browser fingerprints
- Uses standard Playwright with Malenia stealth module
- Automatic fallback to manual stealth

See [MALENIA_STEALTH.md](MALENIA_STEALTH.md) for details.

## Output Format

The scraper saves job data to a JSON file (default: `data/jobs.json`) with the following structure:

```json
[
  {
    "title": "Senior Software Engineer",
    "company": "Tech Company Inc.",
    "location": "San Francisco, CA",
    "posted_date": "2 days ago",
    "job_url": "https://www.linkedin.com/jobs/view/...",
    "description": "Job description text...",
    "scraped_at": "2025-11-14T10:30:00Z",
    "search_query": {
      "role": "Software Engineer",
      "location": "San Francisco, CA"
    }
  }
]
```

## Project Structure

```
browser_use_trial/
├── src/
│   ├── main.py                 # CLI entry point
│   ├── browser_setup.py        # Playwright browser configuration
│   ├── config_loader.py        # YAML configuration loader
│   ├── linkedin_job_scraper.py # Main scraper logic
│   └── human_behavior.py       # Human-like interaction simulation
├── config/
│   ├── jobs.yaml               # Your job search configuration
│   └── jobs.sample.yaml        # Sample configuration
├── data/
│   └── jobs.json               # Output file (generated)
├── .env                        # Environment variables (create from .env.example)
├── env.example                 # Example environment variables
├── requirements.txt            # Python dependencies
├── UI_NAVIGATION_UPDATE.md     # Technical details on UI navigation
└── README.md                   # This file
```

## Troubleshooting

**"li_at token not found"**
- Ensure your `.env` file exists and contains a valid `LI_AT` token

**Browser detection issues**
- The scraper uses stealth techniques, but LinkedIn may still detect automation
- Try running in non-headless mode (`HEADLESS=false` in `.env`)
- Ensure your `li_at` token is fresh and valid

**OpenAI API errors**
- Verify your `OPENAI_API_KEY` is valid and has sufficient credits
- Browser-Use requires OpenAI API access for AI-powered navigation

**No jobs found**
- Check your search criteria in `config/jobs.yaml`
- Try broader search terms or different locations
- Verify you're logged into LinkedIn (check cookies)

## Limitations

- LinkedIn may rate-limit or block automated access
- Job descriptions may be truncated for non-premium accounts
- Some job details may require additional navigation
- Respects LinkedIn's terms of service - use responsibly

## License

MIT License - Use at your own risk

## Disclaimer

This tool is for educational purposes. Ensure you comply with LinkedIn's Terms of Service and use responsibly. Automated scraping may violate LinkedIn's policies.

