# Changelog

All notable changes to the LinkedIn Job Scraper project.

## [2.1.0] - 2025-11-14 - Undetected-Playwright Integration

### Added
- **Undetected-Playwright** integration for enhanced stealth
- Automatic fallback to standard Playwright if undetected-playwright unavailable
- Comprehensive documentation in `UNDETECTED_PLAYWRIGHT.md`
- Conditional stealth application based on library availability

### Changed
- Simplified browser arguments (undetected-playwright handles most stealth)
- Updated `browser_setup.py` to use undetected-playwright by default
- Modified `apply_stealth()` to be conditional based on library availability
- Updated `requirements.txt` to include undetected-playwright

### Improved
- Better bot detection avoidance
- Less maintenance required for stealth features
- More sophisticated anti-detection than manual scripts
- Graceful degradation if library unavailable

### Documentation
- Added `UNDETECTED_PLAYWRIGHT.md` - Complete guide
- Updated `README.md` with undetected-playwright features
- Added comparison of before/after stealth approaches

## [2.0.0] - 2025-11-14 - UI Navigation & Human Behavior

### Added
- **UI-based navigation** instead of direct URL construction
- **Human-like behavior** simulation module (`human_behavior.py`)
- Form filling with realistic typing patterns
- Filter application through LinkedIn's UI
- Random typing speed (50-200ms per character)
- Occasional typos (3% chance) with corrections
- Mouse movement before clicks
- Random delays between all actions
- Multiple selector fallback strategies

### Changed
- Complete refactor of `_scrape_search()` method
- Now navigates to LinkedIn Jobs homepage first
- Fills search form via UI interactions
- Applies filters through UI instead of URL parameters

### New Methods
- `_perform_job_search_ui()` - Fill search form
- `_apply_filters_ui()` - Apply filters via UI
- `_apply_time_filter()` - Date posted filter
- `_apply_experience_filter()` - Experience level filter
- `_apply_remote_filter()` - Remote/on-site filter

### New Module: `human_behavior.py`
- `random_delay()` - Variable delays
- `type_like_human()` - Human-like typing with typos
- `click_with_movement()` - Mouse movement simulation
- `scroll_slowly()` - Gradual scrolling
- `wait_for_page_load()` - Smart page load waiting
- `random_mouse_movement()` - Random cursor movement
- `select_dropdown_option()` - Human-like dropdown selection

### Documentation
- Added `UI_NAVIGATION_UPDATE.md` - Technical deep dive
- Added `IMPLEMENTATION_SUMMARY_UI_NAV.md` - Implementation summary
- Updated `README.md` with UI navigation details
- Updated `QUICKSTART.md` with how-it-works section

### Performance
- Slower execution (~12-18s vs ~5-8s per search)
- More reliable and human-like
- Better detection avoidance

## [1.1.0] - 2025-11-14 - Browser-Use Fix

### Fixed
- **Browser-Use Agent initialization error** (`'ChatOpenAI' object has no attribute 'provider'`)
- Updated Agent initialization to use correct API
- Create Agent per search instead of reusing

### Changed
- Removed browser/context parameters from Agent initialization
- Simplified Agent creation to just `task` and `llm`
- Agent now manages its own browser session

### Documentation
- Added `BUGFIX_BROWSER_USE.md` - Detailed fix explanation

## [1.0.0] - 2025-11-14 - Initial Release

### Added
- LinkedIn job scraper using Browser-Use and Playwright
- YAML-based configuration for job searches
- Authenticated access using `li_at` token
- AI-powered extraction with Browser-Use
- Fallback to Playwright selectors
- JSON output with structured data
- CLI interface with argument parsing
- Virtual environment setup
- Comprehensive documentation

### Features
- Multiple job searches per run
- Customizable filters (time, experience, remote)
- Dual extraction strategy (AI + fallback)
- Error handling and logging
- Stealth mode with manual scripts

### Modules
- `main.py` - CLI entry point
- `browser_setup.py` - Browser configuration
- `config_loader.py` - YAML configuration
- `linkedin_job_scraper.py` - Main scraper logic

### Documentation
- `README.md` - Main documentation
- `QUICKSTART.md` - 5-minute setup guide
- `EXAMPLES.md` - Usage examples
- `PROJECT_SUMMARY.md` - Technical overview
- `IMPLEMENTATION_COMPLETE.md` - Implementation summary
- `VENV_SETUP.md` - Virtual environment guide

### Configuration
- `config/jobs.yaml` - Job search configuration
- `config/jobs.sample.yaml` - Sample configuration
- `.env` - Environment variables
- `requirements.txt` - Python dependencies

## Version History

- **2.1.0** - Undetected-Playwright integration
- **2.0.0** - UI navigation & human behavior
- **1.1.0** - Browser-Use fix
- **1.0.0** - Initial release

## Upgrade Guide

### From 2.0.0 to 2.1.0
1. Update dependencies: `pip install -r requirements.txt`
2. No code changes needed - automatic upgrade
3. Check logs for "Using undetected-playwright" message

### From 1.x to 2.0.0
1. Update dependencies: `pip install -r requirements.txt`
2. No configuration changes needed
3. Expect slower but more reliable scraping
4. Review new documentation for UI navigation details

## Breaking Changes

### None!
All updates maintain backwards compatibility. Existing configurations work unchanged.

## Deprecations

### Version 2.0.0
- `build_search_url()` in `config_loader.py` - Still available but not used by default
- Direct URL navigation - Replaced with UI navigation

## Known Issues

### Version 2.1.0
- None currently

### Version 2.0.0
- Slower execution due to UI interactions
- Selector fragility if LinkedIn changes HTML
- No pagination support yet

### Version 1.x
- Manual stealth scripts less effective than undetected-playwright
- Direct URL navigation more detectable

## Future Plans

### Planned Features
- [ ] Pagination support (multiple pages)
- [ ] Job description extraction (click into jobs)
- [ ] Configurable human behavior parameters
- [ ] More filter types (company size, industry)
- [ ] CAPTCHA handling
- [ ] Proxy support
- [ ] Multi-account rotation
- [ ] Database storage option
- [ ] Web dashboard
- [ ] Email notifications

### Under Consideration
- [ ] Support for other job sites
- [ ] Job application automation
- [ ] Resume matching
- [ ] Salary analysis
- [ ] Company research integration

## Contributing

This is a personal project, but suggestions are welcome!

## License

MIT License - See LICENSE file

---

**Project**: LinkedIn Job Scraper with Browser-Use  
**Current Version**: 2.1.0  
**Last Updated**: November 14, 2025


