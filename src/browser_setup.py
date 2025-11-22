"""Browser setup module for Playwright with LinkedIn authentication."""

import os
import sys
import logging
from typing import Tuple, Optional
from dotenv import load_dotenv
from playwright.async_api import async_playwright, Browser, BrowserContext
from undetected_playwright import Malenia

# # Try to import Malenia from undetected_playwright for stealth
# try:
#     from undetected_playwright import Malenia
#     MALENIA_AVAILABLE = True
#     logger = logging.getLogger(__name__)
#     logger.info("Using Malenia from undetected_playwright for enhanced stealth")
# except ImportError:
#     MALENIA_AVAILABLE = False
#     logger = logging.getLogger(__name__)
#     logger.warning("Malenia not available, using manual stealth techniques")

MALENIA_AVAILABLE = True
logger = logging.getLogger(__name__)
logger.info("Using Malenia from undetected_playwright for enhanced stealth")

logging.basicConfig(level=logging.INFO)


class BrowserSetup:
    """Handle Playwright browser setup with LinkedIn authentication."""
    
    @staticmethod
    def get_chrome_executable_path() -> Optional[str]:
        """Get Chrome executable path based on OS."""
        if sys.platform == "darwin":  # macOS
            paths = [
                "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "/Applications/Chromium.app/Contents/MacOS/Chromium"
            ]
        elif sys.platform == "win32":  # Windows
            paths = [
                "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
                "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            ]
        else:  # Linux
            paths = [
                "/usr/bin/google-chrome",
                "/usr/bin/chromium-browser",
                "/usr/bin/chromium"
            ]
        
        for path in paths:
            if os.path.exists(path):
                return path
        
        # Return None to use Playwright's bundled browser
        return None
    
    @staticmethod
    def get_os_specific_browser_args() -> list:
        """Get OS-specific browser arguments."""
        # Minimal args - undetected-playwright handles most stealth
        base_args = [
            "--disable-blink-features=AutomationControlled",
            "--no-sandbox",
            "--disable-setuid-sandbox",
            "--disable-infobars",
            "--window-position=0,0",
        ]
        
        # Add OS-specific arguments
        if sys.platform == "darwin":
            base_args.extend([
                "--enable-font-antialiasing",
                "--force-device-scale-factor=1"
            ])
        
        return base_args
    
    @staticmethod
    async def apply_stealth(context: BrowserContext):
        """
        Apply stealth techniques using Malenia or fallback to manual stealth.
        """
        if MALENIA_AVAILABLE:
            # Use Malenia for advanced stealth
            try:
                await Malenia.apply_stealth(context)
                logger.info("Applied Malenia stealth techniques")
            except Exception as e:
                logger.warning(f"Malenia stealth failed, using manual fallback: {e}")
                await BrowserSetup._apply_manual_stealth(context)
        else:
            # Fallback to manual stealth
            await BrowserSetup._apply_manual_stealth(context)
    
    @staticmethod
    async def _apply_manual_stealth(context: BrowserContext):
        """Apply manual stealth techniques as fallback."""
        await context.add_init_script("""
            // Overwrite the `navigator.webdriver` property
            Object.defineProperty(navigator, 'webdriver', {
                get: () => undefined
            });
            
            // Overwrite the `navigator.plugins` property
            Object.defineProperty(navigator, 'plugins', {
                get: () => [1, 2, 3, 4, 5]
            });
            
            // Overwrite the `navigator.languages` property
            Object.defineProperty(navigator, 'languages', {
                get: () => ['en-US', 'en']
            });
            
            // Overwrite the `chrome` property
            window.chrome = {
                runtime: {}
            };
            
            // Overwrite permissions
            const originalQuery = window.navigator.permissions.query;
            window.navigator.permissions.query = (parameters) => (
                parameters.name === 'notifications' ?
                    Promise.resolve({ state: Notification.permission }) :
                    originalQuery(parameters)
            );
        """)
        logger.info("Applied manual stealth techniques (fallback mode)")
    
    @staticmethod
    async def setup_playwright_browser(
        platform_type: str = "LINKEDIN_REGULAR",
        is_headless: Optional[bool] = None
    ) -> Tuple[Browser, BrowserContext]:
        """
        Setup Playwright browser for LinkedIn with authentication.
        
        Args:
            platform_type: Platform type (LINKEDIN_REGULAR, LINKEDIN_RECRUITER_CORPORATE, LINKEDIN_RECRUITER_LITE)
            is_headless: Override headless mode (if None, uses env var or defaults to False)
            
        Returns:
            Tuple of (Browser, BrowserContext)
        """
        logger.info(f"Setting up browser for platform: {platform_type}")
        
        # Load environment variables
        load_dotenv()
        
        # Get tokens
        li_at = os.getenv("LI_AT")
        li_a = os.getenv("LI_A")
        
        if not li_at:
            raise ValueError("LI_AT token not found in environment variables")
        
        # Determine headless mode
        if is_headless is None:
            headless_env = os.getenv("HEADLESS", "false").lower()
            headless = headless_env in ["true", "1", "yes"]
        else:
            headless = is_headless
        
        # Get Chrome path
        chrome_path = BrowserSetup.get_chrome_executable_path()
        if chrome_path:
            logger.info(f"Using Chrome at: {chrome_path}")
        else:
            logger.info("Using Playwright's bundled Chromium")
        
        # Get browser arguments
        browser_args = BrowserSetup.get_os_specific_browser_args()
        
        # Start Playwright
        p = await async_playwright().start()
        
        # Launch browser
        launch_options = {
            "headless": headless,
            "args": browser_args
        }
        
        if chrome_path:
            launch_options["executable_path"] = chrome_path
        
        logger.info(f"Launching browser (headless={headless})")
        browser: Browser = await p.chromium.launch(**launch_options)
        
        # Create context with proper settings
        context = await browser.new_context(
            # viewport={'width': 1920, 'height': 1080},  # Uncomment to set explicit viewport
            # device_scale_factor=1,  # Uncomment to prevent scaling issues
            # user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        
        # Clear all cookies
        await context.clear_cookies()
        logger.info("Cleared existing cookies")
        
        # Set up LinkedIn cookies
        cookies = [
            {
                "domain": ".www.linkedin.com",
                "expirationDate": 1758461023.68547,
                "hostOnly": False,
                "httpOnly": True,
                "name": "li_at",
                "path": "/",
                "sameSite": "None",
                "secure": True,
                "session": False,
                "storeId": "0",
                "value": li_at,
            }
        ]
        
        # Add li_a cookie if available (for recruiter platforms)
        if li_a:
            cookies.append({
                "domain": ".www.linkedin.com",
                "expirationDate": 1729516947.401527,
                "hostOnly": False,
                "httpOnly": False,
                "name": "li_a",
                "path": "/",
                "sameSite": "None",
                "secure": True,
                "session": False,
                "storeId": "0",
                "value": li_a,
            })
            logger.info("Added li_a cookie for recruiter platform")
        
        await context.add_cookies(cookies)
        logger.info("Added LinkedIn authentication cookies")
        
        # Apply stealth techniques
        await BrowserSetup.apply_stealth(context)
        
        logger.info("Browser setup completed successfully")
        return browser, context

