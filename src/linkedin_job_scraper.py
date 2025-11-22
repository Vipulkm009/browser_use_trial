"""LinkedIn job scraper using Browser-Use AI Agent."""

import json
import logging
import asyncio
import random
import re
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
from dotenv import load_dotenv
import os

from browser_use import Agent
from langchain_openai import ChatOpenAI

from .browser_setup import BrowserSetup
from .config_loader import Config, JobSearchConfig
from .human_behavior import HumanBehavior

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LinkedInJobScraper:
    """
    LinkedIn Job Scraper using Browser-Use AI Agent.

    Agent-first architecture where AI agent handles intelligent navigation
    and data extraction, with Playwright fallbacks for reliability.
    """

    def __init__(self, config: Config):
        self.config = config
        self.jobs: List[Dict[str, Any]] = []
        self.browser: Optional[Any] = None
        self.context: Optional[Any] = None
        self.page: Optional[Any] = None

        # Configuration for scrolling behavior
        self.JOB_SCROLL_ATTEMPTS = 3
        self.llm: Optional[ChatOpenAI] = None

    async def scrape_jobs(self):
        """Main scraping workflow using AI Agent control."""
        logger.info("Starting LinkedIn job scraping with AI Agent...")

        # Load environment variables
        load_dotenv()

        # Verify OpenAI API key
        if not os.getenv("OPENAI_API_KEY"):
            raise ValueError("OPENAI_API_KEY not found in environment variables")

        # Setup browser with authentication
        self.browser, self.context = await BrowserSetup.setup_playwright_browser(
            platform_type=self.config.platform_type,
            is_headless=self.config.browser_headless
        )

        try:
            # Create main page
            self.page = await self.context.new_page()
            
            # Initialize LLM once for all agents
            self.llm = ChatOpenAI(model="gpt-4o")

            # Process each job search (single location per search for simplicity)
            for search_config in self.config.get_job_searches():
                logger.info(f"Searching for: {search_config.role} in {search_config.location}")

                try:
                    jobs = await self._scrape_search_with_agent(search_config)
                    self.jobs.extend(jobs)
                    logger.info(f"Found {len(jobs)} jobs for this search")
                except Exception as e:
                    logger.error(f"Error scraping search {search_config.role}: {e}")
                    continue

            # Save results
            self._save_results()

        finally:
            if self.browser:
                await self.browser.close()
                logger.info("Browser closed")
    
    async def _scrape_search_with_agent(self, search_config: JobSearchConfig) -> List[Dict[str, Any]]:
        """Scrape jobs for a single search using AI Agent control."""
        jobs = []

        try:
            # Phase 1: Navigate to jobs page and perform search
            await self._navigate_and_search_with_agent(search_config)

            # Phase 2: Apply filters using agent
            await self._apply_filters_with_agent(search_config)

            # Phase 3: Collect job IDs (hybrid approach)
            job_ids = await self._collect_job_ids_with_agent()

            # Phase 4: Extract job details for each job
            for i, job_id in enumerate(job_ids[:self.config.max_jobs_per_search]):
                logger.info(f"Processing job {i+1}/{min(len(job_ids), self.config.max_jobs_per_search)} (ID: {job_id})")

                try:
                    job_data = await self._scrape_job_details_with_agent(job_id)
                    if job_data:
                        jobs.append(job_data)
                        logger.info(f"Successfully extracted: {job_data.get('title', 'Unknown')}")
                    else:
                        logger.warning(f"Failed to extract job details for ID: {job_id}")
                except Exception as e:
                    logger.error(f"Error extracting job {job_id}: {e}")
                    continue

        except Exception as e:
            logger.error(f"Error in agent-driven search: {e}")
            # Could implement fallback here, but for now just return empty list

        return jobs

    async def _navigate_and_search_with_agent(self, search_config: JobSearchConfig):
        """Navigate to LinkedIn jobs and perform search using AI Agent."""
        logger.info("Phase 1: Agent navigating to jobs page and performing search...")

        # Use Playwright for navigation since we need authenticated session
        # Browser-Use Agent manages its own browser which won't have our auth cookies
        await self._fallback_navigate_and_search(search_config)
        
        # Note: Browser-Use Agent could be used here for intelligent search,
        # but it requires authenticated browser which Agent doesn't support directly
        # So we use Playwright for reliable authenticated navigation

    async def _apply_filters_with_agent(self, search_config: JobSearchConfig):
        """Apply job filters - already applied in navigation phase."""
        logger.info("Phase 2: Filters already applied during search")

        # Filters (Jobs and Date Posted) are already applied in the navigation phase
        # following the original script pattern. No additional filters needed here.

    async def _collect_job_ids_with_agent(self) -> List[str]:
        """Collect job IDs using Playwright approach."""
        logger.info("Phase 3: Collecting job IDs...")

        # Scroll to load all jobs using Playwright
        await self._scroll_to_load_jobs()

        # Extract job IDs using Playwright
        job_ids = await self._extract_job_ids_playwright()
        logger.info(f"✓ Extracted {len(job_ids)} job IDs")

        return job_ids

    async def _scroll_to_load_jobs(self):
        """Scroll to load all jobs on the page."""
        try:
            for scroll_attempt in range(self.JOB_SCROLL_ATTEMPTS):
                await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                await HumanBehavior.random_delay(2000, 3000)

                # Check if we're at the bottom
                current_height = await self.page.evaluate("document.body.scrollHeight")
                scroll_position = await self.page.evaluate("window.pageYOffset + window.innerHeight")

                if scroll_position >= current_height - 100:
                    logger.info("Reached bottom of page")
                    break

            # Scroll back to top
            await self.page.evaluate("window.scrollTo(0, 0)")
            await HumanBehavior.random_delay(1000, 2000)
            logger.info("✓ Completed scrolling to load jobs")
        except Exception as e:
            logger.warning(f"Error scrolling to load jobs: {e}")

    async def _scrape_job_details_with_agent(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Extract job details using Playwright (Agent requires authenticated browser)."""
        logger.info("Phase 4: Extracting job details...")

        # Use Playwright for extraction since we need authenticated session
        # Browser-Use Agent could be used here for intelligent extraction,
        # but it requires authenticated browser which Agent doesn't support directly
        return await self._fallback_scrape_job_details(job_id)

    async def _scrape_company_details_with_agent(self, company_info: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """Extract company details using Playwright (Agent requires authenticated browser)."""
        logger.info("Phase 5: Extracting company details...")

        # Use Playwright for extraction since we need authenticated session
        # The company details are extracted in _extract_company_details_fallback
        # which is called from _fallback_scrape_job_details
        return None

    def _parse_job_details_from_agent(self, agent_result) -> Optional[Dict[str, Any]]:
        """Parse job details from agent result."""
        try:
            if not agent_result or not hasattr(agent_result, 'final_result'):
                return None

            result_text = str(agent_result.final_result())

            # Try to extract structured data from the result
            # This is a simple parser - could be enhanced with better NLP
            job_data = {
                "title": self._extract_field_from_text(result_text, ["title", "job title", "position"]),
                "job_summary": self._extract_field_from_text(result_text, ["summary", "description", "overview"]),
                "location": self._extract_field_from_text(result_text, ["location", "place", "city"]),
                "employment_type": self._extract_field_from_text(result_text, ["employment type", "job type", "type"]),
                "salary_range": self._extract_field_from_text(result_text, ["salary", "pay", "compensation"]),
                "posting_age_text": self._extract_field_from_text(result_text, ["posted", "ago", "date"]),
                "applications_text": self._extract_field_from_text(result_text, ["applicant", "applied"]),
                "skills_matched": [],  # Would need more sophisticated parsing
                "company": {
                    "name": self._extract_field_from_text(result_text, ["company", "employer", "organization"])
                },
                "scraped_at": datetime.utcnow().isoformat() + "Z"
            }

            return job_data

        except Exception as e:
            logger.warning(f"Error parsing job details from agent: {e}")
            return None

    def _parse_company_details_from_agent(self, agent_result) -> Optional[Dict[str, Any]]:
        """Parse company details from agent result."""
        try:
            if not agent_result or not hasattr(agent_result, 'final_result'):
                return None

            result_text = str(agent_result.final_result())

            company_data = {
                "name": self._extract_field_from_text(result_text, ["company name", "name"]),
                "company_website": self._extract_field_from_text(result_text, ["website", "site"]),
                "industry": self._extract_field_from_text(result_text, ["industry", "sector"]),
                "company_size": self._extract_field_from_text(result_text, ["company size", "size", "employees"]),
                "headquarter": self._extract_field_from_text(result_text, ["headquarters", "headquarter", "location"]),
                "founding_year": self._extract_field_from_text(result_text, ["founded", "founding year", "year"]),
                "overview": self._extract_field_from_text(result_text, ["overview", "description", "about"])
            }

            return company_data

        except Exception as e:
            logger.warning(f"Error parsing company details from agent: {e}")
            return None

    def _extract_field_from_text(self, text: str, field_keywords: List[str]) -> Optional[str]:
        """Extract field value from text using keyword matching."""
        text_lower = text.lower()

        for keyword in field_keywords:
            # Look for patterns like "keyword: value" or "keyword - value"
            patterns = [
                f"{keyword}:\\s*([^\\n\\r]+)",
                f"{keyword}\\s*-\\s*([^\\n\\r]+)",
                f"{keyword}\\s*:\\s*([^\\n\\r]+)"
            ]

            for pattern in patterns:
                match = re.search(pattern, text_lower, re.IGNORECASE)
                if match:
                    value = match.group(1).strip()
                    # Clean up common artifacts
                    value = re.sub(r'[•\-\*\s]+$', '', value)
                    return value.title() if value else None

        return None

    async def _extract_job_ids_playwright(self) -> List[str]:
        """Extract job IDs using Playwright selectors."""
        job_ids = []

        try:
            # Wait for job cards to load
            await self.page.wait_for_selector('ul.jobs-search__results-list', timeout=10000)

            # Get all job cards
            job_cards = await self.page.query_selector_all('li.jobs-search-results__list-item')

            for card in job_cards:
                try:
                    # Try multiple selectors for job ID
                    job_id = None

                    # Try data-job-id attribute
                    job_id = await card.get_attribute('data-job-id')
                    if not job_id:
                        # Try data-occludable-job-id
                        job_id = await card.get_attribute('data-occludable-job-id')
                    if not job_id:
                        # Try data-entity-urn
                        urn = await card.get_attribute('data-entity-urn')
                        if urn and 'jobPosting:' in urn:
                            job_id = urn.split('jobPosting:')[-1]

                    if job_id and job_id not in job_ids:
                        job_ids.append(job_id)

                except Exception as e:
                    logger.debug(f"Error extracting job ID from card: {e}")
                    continue

        except Exception as e:
            logger.warning(f"Error extracting job IDs with Playwright: {e}")

        return job_ids

    # ============================================================================
    # FALLBACK METHODS (Playwright-based)
    # ============================================================================

    async def _fallback_navigate_and_search(self, search_config: JobSearchConfig):
        """Fallback navigation and search using Playwright - following original script pattern."""
        logger.info("Using Playwright fallback for navigation and search")

        try:
            # Step 1: Navigate to LinkedIn home page (following original script)
            logger.info("Navigating to LinkedIn home page...")
            await self.page.goto("https://www.linkedin.com")
            await HumanBehavior.random_delay(5000, 10000)

            # Verify successful login
            try:
                await self.page.wait_for_selector(
                    "img.global-nav__me-photo, button.global-nav__primary-link-me-menu-trigger",
                    timeout=10000
                )
                logger.info("✓ Successfully logged in to LinkedIn")
            except Exception as e:
                logger.warning(f"Login verification warning: {e}")

            # Step 2: Enter job role in global search box (following original script)
            await self._perform_global_search(search_config.role)

            # Step 3: Apply jobs filter (following original script)
            await self._apply_jobs_filter()

            # Step 4: Apply date posted filter (following original script)
            await self._apply_date_posted_filter("past_week")

        except Exception as e:
            logger.error(f"Fallback navigation failed: {e}")
            raise

    async def _perform_global_search(self, job_role: str):
        """Perform global search from LinkedIn home page - following original script."""
        logger.info(f"Performing global search for: {job_role}")

        # Try multiple selectors for search input (from original script)
        search_selectors = [
            "#global-nav-search input.search-global-typeahead__input[aria-label*='I']",
            "#global-nav-search input.search-global-typeahead__input",
            "input[placeholder*='Search']",
            "input[aria-label='Search']",
            "input[role='combobox'][aria-autocomplete='list']",
        ]

        search_box = None
        for selector in search_selectors:
            try:
                search_box = self.page.locator(selector).first
                if await search_box.is_visible(timeout=3000):
                    logger.info(f"✓ Found search input using selector: {selector}")
                    break
            except Exception:
                continue

        if not search_box:
            raise Exception("Could not find global search input field")

        # Clear existing text (from original script pattern)
        try:
            await search_box.fill("")
        except Exception:
            try:
                await search_box.click()
                await search_box.press("Control+a")
                await search_box.press("Backspace")
            except Exception:
                pass

        # Type job role character by character with human-like delays (from original script)
        logger.info(f"Typing job role: {job_role}")
        for char in job_role:
            await search_box.type(char, delay=random.randint(100, 300))

        await HumanBehavior.random_delay(2000, 3000)
        await search_box.press("Enter")
        await asyncio.sleep(3)

        logger.info("✓ Global search submitted")

    async def _apply_jobs_filter(self):
        """Apply Jobs filter - following original script."""
        logger.info("Applying Jobs filter...")

        # Try multiple selectors for Jobs filter button (from original script)
        filter_selectors = [
            "ul.search-reusables__filter-list button.search-reusables__filter-pill-button:has-text('Jobs')",
            "button.search-reusables__filter-pill-button:has-text('Jobs')",
            "button:has-text('Jobs')",
        ]

        jobs_filter = None
        for selector in filter_selectors:
            try:
                jobs_filter = self.page.locator(selector).first
                if await jobs_filter.is_visible(timeout=3000):
                    await jobs_filter.click()
                    await asyncio.sleep(2)
                    logger.info(f"✓ Jobs filter applied using selector: {selector}")
                    return
            except Exception:
                continue

        if not jobs_filter:
            logger.warning("Could not find Jobs filter button - may already be applied")

    async def _apply_date_posted_filter(self, date_range: str = "past_week"):
        """Apply date posted filter - following original script."""
        logger.info(f"Applying date posted filter: {date_range}...")

        value_map = {
            "any": ("", "Any time"),
            "past_month": ("r2592000", "Past month"),
            "past_week": ("r604800", "Past week"),
            "past_24_hours": ("r86400", "Past 24 hours"),
        }

        if date_range not in value_map:
            raise ValueError(f"Unsupported date_range: {date_range}")

        suffix, expected_label = value_map[date_range]
        radio_id = f"timePostedRange-{suffix}"

        # Click the date posted filter pill (from original script)
        try:
            pill_btn = self.page.locator("#searchFilter_timePostedRange")
            await pill_btn.wait_for(state="visible", timeout=15000)
            await pill_btn.click()
            await HumanBehavior.random_delay(500, 1000)
            logger.info("✓ Date posted filter pill clicked")
        except Exception as e:
            logger.error(f"Failed to click date posted filter pill: {e}")
            raise

        # Click the radio button label (from original script)
        try:
            label = self.page.locator(f"label[for='{radio_id}']")
            await label.scroll_into_view_if_needed()
            await HumanBehavior.random_delay(300, 500)
            await label.click()
            logger.info(f"✓ Selected date range: {expected_label}")
        except Exception as e:
            logger.error(f"Failed to select date range: {e}")
            raise

        # Click "Show results" button (from original script)
        try:
            show_btn = self.page.locator(
                "div.reusable-search-filters-buttons button.artdeco-button--primary"
            ).first
            await show_btn.scroll_into_view_if_needed()
            await HumanBehavior.random_delay(1000, 2000)
            await show_btn.click()

            # Wait for filter to be applied (from original script)
            await self.page.wait_for_selector(
                f"#searchFilter_timePostedRange:has-text('{expected_label}')",
                timeout=15000
            )
            await asyncio.sleep(1)
            logger.info(f"✓ Date posted filter applied: {expected_label}")
        except Exception as e:
            logger.error(f"Failed to apply date posted filter: {e}")
            raise

    async def _perform_job_search_ui(self, page, search_config: JobSearchConfig):
        """Perform job search using LinkedIn UI with human-like behavior."""
        logger.info(f"Filling search form: {search_config.role} in {search_config.location}")

        try:
            # Find and fill the job title/keywords field
            keywords_selectors = [
                'input[aria-label*="Search by title"]',
                'input[placeholder*="Search by title"]',
                'input.jobs-search-box__text-input[aria-label*="title"]',
                'input#jobs-search-box-keyword-id-ember',
                'input[id*="jobs-search-box-keyword"]'
            ]

            keywords_filled = False
            for selector in keywords_selectors:
                try:
                    if await page.query_selector(selector):
                        await HumanBehavior.type_like_human(page, selector, search_config.role, typo_chance=0.03)
                        keywords_filled = True
                        logger.info(f"Filled keywords field using selector: {selector}")
                        break
                except Exception as e:
                    logger.debug(f"Selector {selector} not found: {e}")
                    continue

            if not keywords_filled:
                logger.warning("Could not find keywords input field")

            await HumanBehavior.random_delay(500, 1000)

            # Find and fill the location field
            location_selectors = [
                'input[aria-label*="City, state, or zip code"]',
                'input[placeholder*="City, state"]',
                'input.jobs-search-box__text-input[aria-label*="location"]',
                'input#jobs-search-box-location-id-ember',
                'input[id*="jobs-search-box-location"]'
            ]

            location_filled = False
            for selector in location_selectors:
                try:
                    if await page.query_selector(selector):
                        # Clear existing location first
                        location_elem = await page.query_selector(selector)
                        await location_elem.click()
                        await HumanBehavior.random_delay(200, 400)
                        await location_elem.fill('')
                        await HumanBehavior.random_delay(100, 200)

                        # Type new location
                        await HumanBehavior.type_like_human(page, selector, search_config.location, typo_chance=0.03)
                        location_filled = True
                        logger.info(f"Filled location field using selector: {selector}")
                        break
                except Exception as e:
                    logger.debug(f"Selector {selector} not found: {e}")
                    continue

            if not location_filled:
                logger.warning("Could not find location input field")

            await HumanBehavior.random_delay(500, 1000)

            # Click search button
            search_button_selectors = [
                'button.jobs-search-box__submit-button',
                'button[aria-label*="Search"]',
                'button[type="submit"]',
                'button.jobs-search-box__submit-button--secondary'
            ]

            search_clicked = False
            for selector in search_button_selectors:
                try:
                    if await page.query_selector(selector):
                        await HumanBehavior.click_with_movement(page, selector)
                        search_clicked = True
                        logger.info(f"Clicked search button using selector: {selector}")
                        break
                except Exception as e:
                    logger.debug(f"Search button selector {selector} not found: {e}")
                    continue

            if not search_clicked:
                # Try pressing Enter as fallback
                logger.info("Search button not found, pressing Enter...")
                await page.keyboard.press('Enter')
                await HumanBehavior.random_delay(500, 1000)

        except Exception as e:
            logger.error(f"Error performing job search UI: {e}")
            raise
    
    async def _fallback_apply_filters(self, search_config: JobSearchConfig):
        """Fallback filter application using Playwright."""
        logger.info("Using Playwright fallback for filter application")

        try:
            # Wait for filters to be available
            await HumanBehavior.random_delay(1000, 2000)

            # Apply time filter (Date Posted)
            if search_config.time_filter:
                await self._apply_time_filter(self.page, search_config.time_filter)

            # Apply experience level filter
            if search_config.experience_level:
                await self._apply_experience_filter(self.page, search_config.experience_level)

            # Apply remote filter
            if search_config.remote_filter:
                await self._apply_remote_filter(self.page, search_config.remote_filter)

            logger.info("✓ Filters applied with fallback")

        except Exception as e:
            logger.warning(f"Fallback filter application failed: {e}")

    async def _fallback_scrape_job_details(self, job_id: str) -> Optional[Dict[str, Any]]:
        """Fallback job detail extraction using Playwright."""
        logger.info(f"Using Playwright fallback for job {job_id}")

        try:
            # Click on job card
            await self._click_job_card_fallback(job_id)

            # Extract job details
            job_data = await self._extract_job_details_fallback()
            if job_data:
                job_data["identifier"] = job_id

                # Extract company details
                company_data = await self._extract_company_details_fallback()
                if company_data:
                    job_data["company"] = company_data

                return job_data

        except Exception as e:
            logger.warning(f"Fallback job extraction failed for {job_id}: {e}")

        return None

    async def _click_job_card_fallback(self, job_id: str):
        """Click on job card using Playwright selectors."""
        xpath_options = [
            f'//div[@class="job-card-job-posting-card-wrapper" and @data-job-id="{job_id}"]',
            f'//li[@class="semantic-search-results-list__list-item"]//div[@data-job-id="{job_id}"]',
            f'//li[@data-occludable-job-id="{job_id}"]',
            f'//li/div[@data-job-id="{job_id}"]',
            f'//div[@data-job-id="{job_id}"]',
        ]

        for xpath in xpath_options:
            try:
                card = self.page.locator(xpath).first
                if await card.count() > 0:
                    await card.scroll_into_view_if_needed()
                    await HumanBehavior.random_delay(500, 1000)
                    await card.click()
                    await HumanBehavior.random_delay(2000, 3000)
                    logger.info("✓ Job card clicked with fallback")
                    return
            except Exception:
                continue

        raise Exception(f"Could not find job card for job_id={job_id}")

    async def _extract_job_details_fallback(self) -> Optional[Dict[str, Any]]:
        """Extract job details using Playwright selectors."""
        try:
            data = {
                "title": "",
                "job_summary": "",
                "description": "",
                "location": "",
                "employment_type": "",
                "posting_age_text": "",
                "applications_text": "",
                "scraped_at": datetime.utcnow().isoformat() + "Z"
            }

            # Extract title
            title_selectors = [
                "div.job-title",
                ".job-details-jobs-unified-top-card__job-title h1",
                ".job-details-jobs-unified-top-card__job-title a",
                "h1.t-24.t-bold.inline",
            ]

            for selector in title_selectors:
                try:
                    title_elem = self.page.locator(selector).first
                    if await title_elem.is_visible(timeout=6000):
                        data["title"] = (await title_elem.inner_text()).strip()
                        break
                except Exception:
                    continue

            # Extract summary and location
            try:
                summary_elem = self.page.locator(
                    "div.primary-description-container, .job-details-jobs-unified-top-card__tertiary-description-container"
                ).first
                if await summary_elem.is_visible(timeout=5000):
                    summary_text = await summary_elem.inner_text()
                    data["job_summary"] = summary_text.strip()

                    # Try to extract location from spans
                    spans = await summary_elem.locator(".tvm__text").all()
                    if len(spans) > 0:
                        data["location"] = (await spans[0].inner_text()).strip()
            except Exception:
                pass

            # Extract description
            try:
                desc_elem = self.page.locator(
                    "article.jobs-description__container #job-details, div#job-details"
                ).first
                if await desc_elem.is_visible(timeout=5000):
                    data["description"] = (await desc_elem.inner_text()).strip()
            except Exception:
                pass

            return data

        except Exception as e:
            logger.warning(f"Error extracting job details with fallback: {e}")
            return None

    async def _extract_company_details_fallback(self) -> Optional[Dict[str, Any]]:
        """Extract company details using Playwright selectors."""
        try:
            company_link = self.page.locator(
                "div.job-details-jobs-unified-top-card__company-name a[href*='/company/']"
            ).first

            if not await company_link.is_visible(timeout=5000):
                return None

            company_url = await company_link.get_attribute("href")
            company_identifier = company_url.split("//")[1].split("/")[2]

            # Open company page in new tab
            company_page = await self.context.new_page()
            try:
                await company_page.goto(company_url)
                await HumanBehavior.random_delay(5000, 10000)

                # Click About tab
                try:
                    about_tab = company_page.locator("a[href*='/about/']:has-text('About')").first
                    await about_tab.click()
                    await HumanBehavior.random_delay(2000, 3000)
                except Exception:
                    pass

                company_data = {
                    "name": "",
                    "identifier": company_identifier,
                    "company_url": company_url,
                    "company_website": "",
                    "overview": "",
                    "industry": "",
                    "company_size": "",
                    "headquarter": "",
                    "founding_year": None,
                }

                # Extract name
                try:
                    name_elem = company_page.locator("h1.org-top-card-summary__title").first
                    if await name_elem.is_visible(timeout=5000):
                        company_data["name"] = (await name_elem.inner_text()).strip()
                except Exception:
                    pass

                # Extract other details from About section
                try:
                    section = company_page.locator("section.org-about-module__margin-bottom").first
                    if await section.is_visible(timeout=20000):
                        # Extract overview
                        try:
                            overview_elem = section.locator("h2:has-text('Overview') + p").first
                            company_data["overview"] = (await overview_elem.inner_text()).strip()
                        except Exception:
                            pass

                        # Extract website
                        try:
                            website_elem = section.locator("dt:has(h3:has-text('Website')) + dd a").first
                            company_data["company_website"] = await website_elem.get_attribute("href") or ""
                        except Exception:
                            pass

                        # Extract industry
                        try:
                            industry_elem = section.locator("dt:has(h3:has-text('Industry')) + dd").first
                            company_data["industry"] = (await industry_elem.inner_text()).strip()
                        except Exception:
                            pass

                        # Extract company size
                        try:
                            size_elem = section.locator("dt:has(h3:has-text('Company size')) + dd").first
                            company_data["company_size"] = (await size_elem.inner_text()).strip()
                        except Exception:
                            pass

                        # Extract headquarters
                        try:
                            hq_elem = section.locator("dt:has(h3:has-text('Headquarters')) + dd").first
                            company_data["headquarter"] = (await hq_elem.inner_text()).strip()
                        except Exception:
                            pass

                        # Extract founding year
                        try:
                            year_elem = section.locator("dt:has(h3:has-text('Founded')) + dd").first
                            year_text = (await year_elem.inner_text()).strip()
                            if year_text.isdigit():
                                company_data["founding_year"] = int(year_text)
                        except Exception:
                            pass

                except Exception as e:
                    logger.warning(f"Error extracting company details: {e}")

                return company_data

            finally:
                await company_page.close()

        except Exception as e:
            logger.warning(f"Error extracting company details with fallback: {e}")
            return None

    # ============================================================================
    # LEGACY FILTER METHODS (kept for fallback)
    # ============================================================================
    
    async def _apply_time_filter(self, page, time_filter: str):
        """Apply time filter (Date Posted)."""
        try:
            # Click on Date Posted filter button
            date_filter_selectors = [
                'button[aria-label*="Date posted filter"]',
                'button:has-text("Date posted")',
                'button:has-text("Date Posted")'
            ]
            
            for selector in date_filter_selectors:
                try:
                    if await page.query_selector(selector):
                        await HumanBehavior.click_with_movement(page, selector)
                        await HumanBehavior.random_delay(500, 1000)
                        break
                except:
                    continue
            
            # Map time filter to LinkedIn options
            time_map = {
                "24hr": "Past 24 hours",
                "week": "Past week",
                "month": "Past month"
            }
            
            if time_filter in time_map:
                filter_text = time_map[time_filter]
                # Click the appropriate option
                option_selectors = [
                    f'label:has-text("{filter_text}")',
                    f'li:has-text("{filter_text}")',
                    f'div:has-text("{filter_text}")'
                ]
                
                for selector in option_selectors:
                    try:
                        if await page.query_selector(selector):
                            await HumanBehavior.click_with_movement(page, selector)
                            await HumanBehavior.random_delay(500, 1000)
                            logger.info(f"Applied time filter: {filter_text}")
                            break
                    except:
                        continue
            
        except Exception as e:
            logger.warning(f"Could not apply time filter: {e}")
    
    async def _apply_experience_filter(self, page, experience_level: str):
        """Apply experience level filter."""
        try:
            # Click on Experience Level filter button
            exp_filter_selectors = [
                'button[aria-label*="Experience level filter"]',
                'button:has-text("Experience level")',
                'button:has-text("Experience Level")'
            ]
            
            for selector in exp_filter_selectors:
                try:
                    if await page.query_selector(selector):
                        await HumanBehavior.click_with_movement(page, selector)
                        await HumanBehavior.random_delay(500, 1000)
                        break
                except:
                    continue
            
            # Map experience level to LinkedIn options
            exp_map = {
                "internship": "Internship",
                "entry_level": "Entry level",
                "associate": "Associate",
                "mid_senior": "Mid-Senior level",
                "director": "Director",
                "executive": "Executive"
            }
            
            if experience_level in exp_map:
                filter_text = exp_map[experience_level]
                # Click the appropriate option
                option_selectors = [
                    f'label:has-text("{filter_text}")',
                    f'li:has-text("{filter_text}")',
                    f'div:has-text("{filter_text}")'
                ]
                
                for selector in option_selectors:
                    try:
                        if await page.query_selector(selector):
                            await HumanBehavior.click_with_movement(page, selector)
                            await HumanBehavior.random_delay(500, 1000)
                            logger.info(f"Applied experience filter: {filter_text}")
                            break
                    except:
                        continue
            
        except Exception as e:
            logger.warning(f"Could not apply experience filter: {e}")
    
    async def _apply_remote_filter(self, page, remote_filter: str):
        """Apply remote/on-site filter."""
        try:
            # Click on Remote filter button
            remote_filter_selectors = [
                'button[aria-label*="Remote filter"]',
                'button:has-text("Remote")',
                'button:has-text("On-site/remote")'
            ]
            
            for selector in remote_filter_selectors:
                try:
                    if await page.query_selector(selector):
                        await HumanBehavior.click_with_movement(page, selector)
                        await HumanBehavior.random_delay(500, 1000)
                        break
                except:
                    continue
            
            # Map remote filter to LinkedIn options
            remote_map = {
                "on_site": "On-site",
                "remote": "Remote",
                "hybrid": "Hybrid"
            }
            
            if remote_filter in remote_map:
                filter_text = remote_map[remote_filter]
                # Click the appropriate option
                option_selectors = [
                    f'label:has-text("{filter_text}")',
                    f'li:has-text("{filter_text}")',
                    f'div:has-text("{filter_text}")'
                ]
                
                for selector in option_selectors:
                    try:
                        if await page.query_selector(selector):
                            await HumanBehavior.click_with_movement(page, selector)
                            await HumanBehavior.random_delay(500, 1000)
                            logger.info(f"Applied remote filter: {filter_text}")
                            break
                    except:
                        continue
            
        except Exception as e:
            logger.warning(f"Could not apply remote filter: {e}")
    
    def _save_results(self):
        """Save scraped jobs to JSON file."""
        output_path = self.config.get_output_path()
        
        # Load existing data if appending
        existing_jobs = []
        if self.config.output_append and output_path.exists():
            try:
                with open(output_path, 'r') as f:
                    existing_jobs = json.load(f)
            except Exception as e:
                logger.warning(f"Could not load existing jobs: {e}")
        
        # Combine and save
        all_jobs = existing_jobs + self.jobs
        
        with open(output_path, 'w') as f:
            json.dump(all_jobs, f, indent=2)
        
        logger.info(f"Saved {len(self.jobs)} new jobs to {output_path}")
        logger.info(f"Total jobs in file: {len(all_jobs)}")


async def main(config_path: str = "config/jobs.yaml"):
    """Main entry point for the scraper."""
    try:
        # Load configuration
        config = Config(config_path)
        
        # Create and run scraper
        scraper = LinkedInJobScraper(config)
        await scraper.scrape_jobs()
        
        logger.info("Scraping completed successfully!")
        
    except Exception as e:
        logger.error(f"Scraping failed: {e}")
        raise


if __name__ == "__main__":
    import sys
    
    config_path = sys.argv[1] if len(sys.argv) > 1 else "config/jobs.yaml"
    asyncio.run(main(config_path))

