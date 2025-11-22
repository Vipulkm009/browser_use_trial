# UI Navigation Update

## Overview

The LinkedIn Job Scraper has been updated to use **UI-based navigation** instead of direct URL construction. This makes the scraper more robust and human-like.

## What Changed

### Before (URL-Based)
The scraper constructed LinkedIn job search URLs with parameters and navigated directly to results:
```python
# Built URL like: https://www.linkedin.com/jobs/search/?keywords=Software%20Engineer&location=San%20Francisco
await page.goto(search_url)
```

### After (UI-Based)
The scraper now:
1. Navigates to LinkedIn Jobs homepage
2. Fills in the search form fields (job title, location)
3. Clicks the search button
4. Applies filters through the UI
5. Scrapes the results

```python
# Navigate to jobs page
await page.goto("https://www.linkedin.com/jobs/")

# Fill search form with human-like typing
await type_like_human(page, keywords_field, "Software Engineer")
await type_like_human(page, location_field, "San Francisco")

# Click search button
await click_with_movement(page, search_button)

# Apply filters through UI
await apply_filters_ui(page, search_config)
```

## Key Features

### 1. Human-Like Behavior

The scraper now mimics human behavior to avoid detection:

- **Random typing speed**: Varies between 50-200ms per character
- **Occasional typos**: 3% chance of typing wrong character, then correcting
- **Thinking pauses**: Random pauses during typing
- **Mouse movement**: Moves cursor to elements before clicking
- **Random delays**: Variable wait times between actions

### 2. Robust Selector Strategy

Uses multiple fallback selectors for each element:
```python
keywords_selectors = [
    'input[aria-label*="Search by title"]',
    'input[placeholder*="Search by title"]',
    'input.jobs-search-box__text-input[aria-label*="title"]',
    'input#jobs-search-box-keyword-id-ember',
    'input[id*="jobs-search-box-keyword"]'
]
```

### 3. Filter Application

Filters are now applied through LinkedIn's UI:
- **Date Posted**: Past 24 hours, Past week, Past month
- **Experience Level**: Internship, Entry level, Mid-Senior, etc.
- **Remote**: On-site, Remote, Hybrid

### 4. Error Handling

Graceful degradation at multiple levels:
1. If UI interaction fails → logs warning and continues
2. If Browser-Use agent fails → falls back to Playwright selectors
3. If filter application fails → continues with unfiltered results

## New Module: `human_behavior.py`

A dedicated module for human-like interactions:

### Functions

**`random_delay(min_ms, max_ms)`**
- Adds random delays between actions

**`type_like_human(page, selector, text, typo_chance)`**
- Types with variable speed
- Occasionally makes typos and corrects them
- Adds thinking pauses

**`click_with_movement(page, selector)`**
- Moves mouse to element before clicking
- Clicks at random position within element

**`scroll_slowly(page, distance)`**
- Scrolls in multiple steps with delays

**`wait_for_page_load(page, min_wait, max_wait)`**
- Waits for network idle + random delay

## Updated Workflow

### Step-by-Step Process

1. **Navigate to LinkedIn Jobs**
   ```
   https://www.linkedin.com/jobs/
   ```

2. **Fill Search Form**
   - Find keywords input field (multiple selectors)
   - Type job title with human-like behavior
   - Find location input field
   - Clear existing location
   - Type new location with human-like behavior

3. **Submit Search**
   - Find and click search button
   - Fallback to pressing Enter if button not found

4. **Apply Filters** (if specified in config)
   - Click filter dropdown
   - Select appropriate option
   - Wait for results to update

5. **Extract Jobs**
   - Use Browser-Use AI agent (primary)
   - Fallback to Playwright selectors (secondary)

6. **Save Results**
   - Structure data as JSON
   - Save to configured output file

## Configuration

No changes to YAML configuration needed! The same fields are used:

```yaml
job_searches:
  - role: "Software Engineer"          # → Fills keywords field
    location: "San Francisco, CA"      # → Fills location field
    time_filter: "week"                # → Clicks "Past week" filter
    experience_level: "mid_senior"     # → Clicks "Mid-Senior level" filter
    remote_filter: "remote"            # → Clicks "Remote" filter
```

## Benefits

### 1. More Robust
- Adapts to LinkedIn UI changes better than URL parameters
- Multiple fallback selectors for each element
- Graceful error handling

### 2. More Human-Like
- Typing with variable speed and occasional typos
- Mouse movement before clicks
- Random delays between actions
- Harder to detect as automation

### 3. Better Filter Support
- Uses LinkedIn's native filter UI
- More reliable than URL parameters
- Supports all LinkedIn filter options

### 4. Easier to Maintain
- Clear separation of concerns
- Reusable human behavior module
- Well-documented selector strategies

## Debugging

### Enable Verbose Logging

```bash
python -m src.main --verbose
```

### Watch the Browser

Set `HEADLESS=false` in `.env` to see the scraper in action:
```env
HEADLESS=false
```

### Check Logs

Look for these log messages:
- `"Navigating to LinkedIn Jobs page..."`
- `"Filling search form: ..."`
- `"Filled keywords field using selector: ..."`
- `"Clicked search button using selector: ..."`
- `"Applying filters..."`
- `"Applied time filter: ..."`

## Troubleshooting

### "Could not find keywords input field"
- LinkedIn may have changed their HTML structure
- Check browser console for actual selectors
- Add new selectors to `keywords_selectors` list

### "Search button not found, pressing Enter..."
- This is normal fallback behavior
- The search should still work

### "Could not apply X filter"
- Filters are optional - scraping continues anyway
- Check if you're logged in correctly
- Some filters may not be available for all accounts

### Filters not working
- Ensure you're using correct filter values in YAML
- Check logs to see which selectors were tried
- LinkedIn's filter UI may vary by region/account type

## Performance

### Timing Comparison

**URL-Based (Old)**:
- Navigate to results: ~2-3 seconds
- Total per search: ~5-8 seconds

**UI-Based (New)**:
- Navigate + fill form + apply filters: ~8-12 seconds
- Total per search: ~12-18 seconds

The UI-based approach is slower but more reliable and human-like.

## Future Enhancements

Potential improvements:
- [ ] Pagination support (scroll through multiple pages)
- [ ] Job description extraction (click into each job)
- [ ] Save/unsave jobs through UI
- [ ] Apply to jobs automatically
- [ ] Handle LinkedIn's "Are you human?" challenges
- [ ] Support for more filter types (company size, industry, etc.)

## Migration Guide

### For Existing Users

**No action required!** Your existing YAML configuration files will work without changes.

The scraper automatically uses the new UI navigation approach while maintaining the same configuration format.

### For Developers

If you've customized the scraper:

1. **URL building is deprecated**: The `build_search_url()` method in `config_loader.py` is no longer used by default but kept for backwards compatibility.

2. **New dependencies**: The scraper now uses `human_behavior.py` module for interactions.

3. **New methods**:
   - `_perform_job_search_ui()` - Fills search form
   - `_apply_filters_ui()` - Applies filters
   - `_apply_time_filter()` - Applies date filter
   - `_apply_experience_filter()` - Applies experience filter
   - `_apply_remote_filter()` - Applies remote filter

## Technical Details

### Selector Strategy

The scraper uses a **cascading selector strategy**:
1. Try aria-label selectors (most semantic)
2. Try placeholder selectors (common)
3. Try class-based selectors (specific)
4. Try ID selectors (unique but fragile)
5. Try partial ID matches (more flexible)

### Human Behavior Parameters

Configurable in `human_behavior.py`:
- `typo_chance`: 0.03 (3% chance of typo)
- `min_delay`: 100-500ms between actions
- `typing_speed`: 50-200ms per character
- `thinking_pause`: 300-800ms occasionally

### Error Recovery

Three levels of fallback:
1. **UI interaction level**: Try multiple selectors
2. **Extraction level**: Browser-Use → Playwright selectors
3. **Search level**: Log error and continue to next search

## Conclusion

The UI navigation update makes the scraper more robust, human-like, and maintainable while keeping the same easy-to-use YAML configuration format.

For questions or issues, check the logs with `--verbose` flag and ensure `HEADLESS=false` to watch the scraper in action.


