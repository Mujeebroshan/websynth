import cssutils
import logging

# Suppress cssutils warnings
cssutils.log.setLevel(logging.CRITICAL)

def validate_css(css_code: str) -> bool:
    try:
        sheet = cssutils.parseString(css_code)
        return len(sheet.cssRules) >= 0  # Just check if it parses without catastrophic error
    except Exception:
        return False
