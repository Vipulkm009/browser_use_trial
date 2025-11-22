# Quick Start Guide

Get up and running with the LinkedIn Job Scraper in 5 minutes!

## 1. Install Dependencies

```bash
# Run the setup script (recommended)
./setup.sh
```

This will:
- Create a virtual environment (`.venv`)
- Install all dependencies
- Install Playwright browsers
- Set up configuration files

Or manually:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```

## 2. Configure Environment Variables

Create a `.env` file:

```bash
cp .env.example .env
```

Edit `.env` and add your credentials:

```env
LI_AT=your_linkedin_li_at_token
OPENAI_API_KEY=your_openai_api_key
HEADLESS=false
```

### How to Get Your LinkedIn Token (li_at)

1. Open LinkedIn in your browser and log in
2. Press F12 to open Developer Tools
3. Go to **Application** tab → **Cookies** → `https://www.linkedin.com`
4. Find the cookie named `li_at`
5. Copy its value and paste it in your `.env` file

## 3. Configure Job Searches

Edit `config/jobs.yaml`:

```yaml
platform_type: LINKEDIN_REGULAR

job_searches:
  - role: "Python Developer"
    location: "Remote"
    time_filter: "week"
    experience_level: "mid_senior"
    remote_filter: "remote"

max_jobs_per_search: 10

output:
  file_path: "data/jobs.json"
  append: false
```

## 4. Run the Scraper

Activate the virtual environment:

```bash
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

Run the scraper:

```bash
python -m src.main
```

Or with a custom config:

```bash
python -m src.main --config my_config.yaml
```

## 5. View Results

Check the output file:

```bash
cat data/jobs.json
```

The results will be in JSON format with job details including:
- Job title
- Company name
- Location
- Posted date
- Job URL
- Search query used

## How It Works

The scraper uses **UI navigation** to interact with LinkedIn naturally:

1. Opens LinkedIn Jobs page
2. Fills in search form (job title + location) with human-like typing
3. Clicks search button
4. Applies filters through the UI
5. Extracts job data using AI + fallback methods

**Human-like behavior includes:**
- Random typing speed
- Occasional typos with corrections
- Mouse movement before clicks
- Random pauses between actions

This makes the scraper more robust and harder to detect!

## Troubleshooting

**"LI_AT token not found"**
- Make sure your `.env` file exists and contains `LI_AT=your_token`

**"OPENAI_API_KEY not found"**
- Browser-Use requires OpenAI API access
- Add your API key to `.env`

**Browser opens but doesn't navigate**
- Check that your `li_at` token is valid
- Try logging into LinkedIn manually first
- Set `HEADLESS=false` to see what's happening

**No jobs found**
- Verify your search criteria in `config/jobs.yaml`
- Try broader search terms
- Check that you're logged into LinkedIn (cookies are working)

## Next Steps

- Customize your job searches in `config/jobs.yaml`
- Run multiple searches with different criteria
- Set up scheduled runs with cron or Task Scheduler
- Integrate with other tools via the JSON output

For more details, see [README.md](README.md)

