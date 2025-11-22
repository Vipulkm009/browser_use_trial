"""Human-like behavior simulation for browser interactions."""

import random
import asyncio
import logging

logger = logging.getLogger(__name__)


class HumanBehavior:
    """Simulate human-like behavior in browser interactions."""
    
    @staticmethod
    async def random_delay(min_ms: int = 100, max_ms: int = 500):
        """Add a random delay to simulate human thinking/reaction time."""
        delay = random.uniform(min_ms / 1000, max_ms / 1000)
        await asyncio.sleep(delay)
    
    @staticmethod
    async def type_like_human(page, selector: str, text: str, typo_chance: float = 0.05):
        """
        Type text with human-like characteristics.
        
        Args:
            page: Playwright page object
            selector: CSS selector for input field
            text: Text to type
            typo_chance: Probability of making a typo (0.0 to 1.0)
        """
        element = await page.wait_for_selector(selector, timeout=10000)
        await element.click()
        await HumanBehavior.random_delay(200, 500)
        
        for i, char in enumerate(text):
            # Occasionally make a typo
            if random.random() < typo_chance and i < len(text) - 1:
                # Type wrong character
                wrong_char = random.choice('abcdefghijklmnopqrstuvwxyz')
                await element.type(wrong_char, delay=random.uniform(50, 150))
                await HumanBehavior.random_delay(100, 300)
                
                # Backspace to correct
                await page.keyboard.press('Backspace')
                await HumanBehavior.random_delay(50, 150)
            
            # Type the correct character with variable speed
            delay = random.uniform(50, 200)
            await element.type(char, delay=delay)
            
            # Occasionally pause (thinking)
            if random.random() < 0.1:
                await HumanBehavior.random_delay(300, 800)
        
        logger.debug(f"Typed '{text}' with human-like behavior")
    
    @staticmethod
    async def click_with_movement(page, selector: str):
        """
        Click element with mouse movement simulation.
        
        Args:
            page: Playwright page object
            selector: CSS selector for element to click
        """
        element = await page.wait_for_selector(selector, timeout=10000)
        
        # Get element position
        box = await element.bounding_box()
        if box:
            # Move to a random point within the element
            x = box['x'] + random.uniform(box['width'] * 0.3, box['width'] * 0.7)
            y = box['y'] + random.uniform(box['height'] * 0.3, box['height'] * 0.7)
            
            # Move mouse to element
            await page.mouse.move(x, y)
            await HumanBehavior.random_delay(100, 300)
        
        # Click
        await element.click()
        await HumanBehavior.random_delay(200, 500)
        
        logger.debug(f"Clicked element: {selector}")
    
    @staticmethod
    async def scroll_slowly(page, distance: int = 300):
        """
        Scroll page slowly like a human.
        
        Args:
            page: Playwright page object
            distance: Distance to scroll in pixels
        """
        steps = random.randint(3, 6)
        step_size = distance // steps
        
        for _ in range(steps):
            await page.evaluate(f"window.scrollBy(0, {step_size})")
            await HumanBehavior.random_delay(100, 300)
        
        logger.debug(f"Scrolled {distance}px in {steps} steps")
    
    @staticmethod
    async def random_mouse_movement(page):
        """Move mouse randomly to simulate natural behavior."""
        viewport_size = page.viewport_size
        if viewport_size:
            x = random.uniform(100, viewport_size['width'] - 100)
            y = random.uniform(100, viewport_size['height'] - 100)
            await page.mouse.move(x, y)
            await HumanBehavior.random_delay(50, 150)
    
    @staticmethod
    async def select_dropdown_option(page, selector: str, value: str):
        """
        Select dropdown option with human-like behavior.
        
        Args:
            page: Playwright page object
            selector: CSS selector for dropdown
            value: Value to select
        """
        await HumanBehavior.click_with_movement(page, selector)
        await HumanBehavior.random_delay(300, 600)
        
        # Select the option
        await page.select_option(selector, value)
        await HumanBehavior.random_delay(200, 400)
        
        logger.debug(f"Selected '{value}' from dropdown: {selector}")
    
    @staticmethod
    async def wait_for_page_load(page, min_wait: int = 1000, max_wait: int = 3000, wait_state: str = 'domcontentloaded'):
        """
        Wait for page to load with random delay.
        
        Args:
            page: Playwright page object
            min_wait: Minimum wait time in milliseconds
            max_wait: Maximum wait time in milliseconds
            wait_state: Load state to wait for ('load', 'domcontentloaded', 'networkidle')
        """
        try:
            await page.wait_for_load_state(wait_state, timeout=15000)
        except Exception as e:
            logger.warning(f"Page load state '{wait_state}' timeout, continuing anyway: {e}")
        await HumanBehavior.random_delay(min_wait, max_wait)

