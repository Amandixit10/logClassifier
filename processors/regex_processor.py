
import re

# Define regex patterns and their corresponding categories
regex_patterns = {
    r"Started (POST|GET)": "API Call",
    r"Completed \d{3} OK": "HTTP Status",
    r"Rendering": "Rendering",
    r"Import facts": "Import Facts",
    r"Rails cache backend": "System Notification",
    r"Fetching RSS failed": "Error",
    r"SocketError": "Error"
}

def classify_with_regex(message: str) -> str | None:
    """
    Classify a log message using predefined regex patterns.
    Returns the category if a pattern matches, otherwise None.
    """
    for pattern, label in regex_patterns.items():
        if re.search(pattern, message, re.IGNORECASE):
            return label
    return None
