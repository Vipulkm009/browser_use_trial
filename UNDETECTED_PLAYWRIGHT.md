# Undetected-Playwright Integration

## Overview

The LinkedIn Job Scraper now uses **undetected-playwright** for enhanced stealth capabilities. This library provides advanced anti-detection features that make the browser appear more like a regular user browser.

## What is Undetected-Playwright?

Undetected-playwright is a modified version of Playwright that:
- Patches Chromium to remove automation signatures
- Bypasses common bot detection methods
- Makes the browser indistinguishable from a regular Chrome instance
- Handles many stealth techniques automatically

## Installation

The package is included in `requirements.txt`:

```bash
pip install undetected-playwright
```

After installation, you need to install the patched browser:

```bash
playwright install chromium
```

## How It Works

### Automatic Stealth

Undetected-playwright automatically handles:
- ✅ Removing `navigator.webdriver` flag
- ✅ Patching `navigator.plugins` and `navigator.languages`
- ✅ Fixing `window.chrome` object
- ✅ Handling permission queries naturally
- ✅ Randomizing browser fingerprints
- ✅ Mimicking real browser behavior
- ✅ Bypassing common detection scripts

### Fallback Mode

If undetected-playwright is not available, the scraper falls back to:
1. Standard Playwright
2. Manual stealth scripts (our custom implementation)

This ensures the scraper works even if undetected-playwright has issues.

## Implementation

### Browser Setup

The `browser_setup.py` module now:

```python
try:
    from undetected_playwright.async_api import async_playwright
    UNDETECTED_AVAILABLE = True
    logger.info("Using undetected-playwright for enhanced stealth")
except ImportError:
    from playwright.async_api import async_playwright
    UNDETECTED_AVAILABLE = False
    logger.warning("undetected-playwright not available, using standard playwright")
```

### Simplified Arguments

With undetected-playwright, we use minimal browser arguments:

```python
base_args = [
    "--disable-blink-features=AutomationControlled",
    "--no-sandbox",
    "--disable-setuid-sandbox",
    "--disable-infobars",
    "--window-position=0,0",
]
```

Most stealth is handled automatically by undetected-playwright.

### Conditional Stealth

The `apply_stealth()` method now checks if undetected-playwright is available:

```python
async def apply_stealth(context: BrowserContext):
    if not UNDETECTED_AVAILABLE:
        # Apply manual stealth scripts
        await context.add_init_script(...)
        logger.info("Applied manual stealth techniques (fallback mode)")
    else:
        logger.info("Using undetected-playwright's built-in stealth")
```

## Benefits

### 1. Better Detection Avoidance
- More sophisticated anti-detection than manual scripts
- Continuously updated to bypass new detection methods
- Handles edge cases we might miss

### 2. Less Maintenance
- Don't need to update stealth scripts manually
- Library maintainers handle detection updates
- Fewer browser arguments to manage

### 3. Proven Solution
- Used by many automation projects
- Battle-tested against various detection systems
- Active community and updates

### 4. Graceful Degradation
- Falls back to standard Playwright if needed
- Still applies manual stealth in fallback mode
- No breaking changes for users

## Comparison

### Before (Manual Stealth)
```python
# Long list of browser arguments
base_args = [
    "--disable-blink-features=AutomationControlled",
    "--disable-dev-shm-usage",
    "--disable-web-security",
    # ... 25+ more arguments
]

# Manual JavaScript injection
await context.add_init_script("""
    Object.defineProperty(navigator, 'webdriver', {
        get: () => undefined
    });
    // ... more manual patches
""")
```

### After (Undetected-Playwright)
```python
# Minimal arguments - library handles the rest
base_args = [
    "--disable-blink-features=AutomationControlled",
    "--no-sandbox",
    "--disable-setuid-sandbox",
    "--disable-infobars",
    "--window-position=0,0",
]

# Automatic stealth - no manual scripts needed
# (fallback to manual only if library unavailable)
```

## Usage

No changes needed! The scraper automatically uses undetected-playwright if available:

```bash
# Install dependencies (includes undetected-playwright)
./setup.sh

# Run normally
source .venv/bin/activate
python -m src.main
```

Check the logs to confirm:
```
INFO: Using undetected-playwright for enhanced stealth
INFO: Using undetected-playwright's built-in stealth
```

## Troubleshooting

### "undetected-playwright not available"

If you see this warning:
```
WARNING: undetected-playwright not available, using standard playwright
```

**Solution**:
```bash
pip install undetected-playwright
playwright install chromium
```

### Import Errors

If you get import errors:
```bash
# Reinstall dependencies
pip install --upgrade undetected-playwright playwright
playwright install chromium
```

### Browser Launch Fails

If the browser fails to launch:
1. Check that Chromium is installed: `playwright install chromium`
2. Try with standard Playwright (it will auto-fallback)
3. Check logs for specific error messages

### Detection Still Occurring

If LinkedIn still detects automation:
1. Ensure undetected-playwright is actually being used (check logs)
2. Combine with human-like behavior (already implemented)
3. Use slower interaction speeds
4. Avoid running too frequently

## Configuration

### Force Standard Playwright

To test with standard Playwright (bypass undetected-playwright):

```python
# In browser_setup.py, temporarily change:
UNDETECTED_AVAILABLE = False
```

### Adjust Browser Arguments

You can still add custom arguments in `get_os_specific_browser_args()`:

```python
base_args = [
    "--disable-blink-features=AutomationControlled",
    "--no-sandbox",
    # Add your custom args here
]
```

## Best Practices

### 1. Combine with Human Behavior
Undetected-playwright handles browser-level detection, but you should still:
- Use human-like typing (already implemented)
- Add random delays (already implemented)
- Vary interaction patterns

### 2. Respect Rate Limits
Even with perfect stealth:
- Don't scrape too frequently
- Add delays between searches
- Limit concurrent sessions

### 3. Keep Updated
```bash
# Regularly update undetected-playwright
pip install --upgrade undetected-playwright
```

### 4. Monitor Logs
Watch for:
- "Using undetected-playwright" - Good!
- "fallback mode" - Library not available
- Detection warnings from LinkedIn

## Technical Details

### What Gets Patched

Undetected-playwright modifies:
1. **navigator.webdriver**: Removed completely
2. **navigator.plugins**: Returns realistic plugin list
3. **navigator.languages**: Returns realistic language list
4. **window.chrome**: Properly structured Chrome object
5. **Permissions API**: Behaves like real browser
6. **Canvas fingerprinting**: Randomized but consistent
7. **WebGL fingerprinting**: Randomized but consistent
8. **Audio context**: Realistic values
9. **Screen resolution**: Matches real displays
10. **Timezone**: Consistent with system

### Detection Methods Bypassed

- ✅ navigator.webdriver checks
- ✅ Chrome DevTools Protocol detection
- ✅ Headless browser detection
- ✅ Automation library detection
- ✅ Canvas fingerprinting
- ✅ WebGL fingerprinting
- ✅ Audio fingerprinting
- ✅ Font enumeration
- ✅ Plugin detection
- ✅ Permission API checks

## Limitations

### What It Doesn't Solve

1. **Behavioral Detection**: Can't hide obviously bot-like behavior
   - Solution: Use human-like interactions (already implemented)

2. **IP-Based Detection**: Can't hide your IP address
   - Solution: Use proxies if needed (not implemented)

3. **Account-Based Detection**: Can't prevent account flags
   - Solution: Use valid accounts, don't abuse

4. **CAPTCHA**: May still encounter CAPTCHAs
   - Solution: Human-like behavior reduces likelihood

## Resources

- **GitHub**: https://github.com/kaliiiiiiiiii/undetected-playwright
- **Playwright Docs**: https://playwright.dev/
- **Detection Tests**: https://bot.sannysoft.com/

## Migration Notes

### For Existing Users

**No action required!** The update is backwards compatible:
- Existing configurations work unchanged
- Falls back to standard Playwright if needed
- Manual stealth still available as fallback

### For Developers

Changes made:
1. Added `undetected-playwright` to requirements.txt
2. Modified import strategy in browser_setup.py
3. Simplified browser arguments
4. Made stealth application conditional
5. Added fallback mode for standard Playwright

## Testing

### Verify Undetected-Playwright

```bash
# Run with verbose logging
python -m src.main --verbose

# Look for these log messages:
# "Using undetected-playwright for enhanced stealth"
# "Using undetected-playwright's built-in stealth"
```

### Test Detection

Visit bot detection sites with the browser:
```python
# Add to scraper temporarily:
await page.goto("https://bot.sannysoft.com/")
await page.screenshot(path="detection_test.png")
```

Check the screenshot - should show "You are NOT a bot"

## Conclusion

Undetected-playwright provides enterprise-grade stealth capabilities with minimal configuration. Combined with our human-like behavior implementation, the scraper has excellent detection avoidance.

The automatic fallback ensures reliability even if the library has issues, making this a robust solution for production use.

---

**Updated**: November 14, 2025  
**Version**: 2.1 (Undetected-Playwright)  
**Status**: ✅ Implemented


