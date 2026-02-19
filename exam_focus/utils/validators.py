import re
from typing import Optional

def validate_domain(domain: str) -> bool:
    """
    Validates if the input string is a valid domain name or wildcard.
    Supports: example.com, *.example.com, sub.example.com
    Physical validation (dns check) is too slow for UI, we utilize regex.
    """
    if not domain:
        return False
        
    # Simple wildcard support
    if domain.startswith("*."):
        domain = domain[2:]
    
    # Regex for domain validation
    # (Simplified version)
    pattern = r"^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$"
    return bool(re.match(pattern, domain)) or domain == "localhost"

def sanitize_domain(domain: str) -> Optional[str]:
    """Cleans up input to return just the domain part."""
    if not domain:
        return None
    
    domain = domain.strip().lower()
    
    # Remove protocol
    if domain.startswith("http://"):
        domain = domain[7:]
    elif domain.startswith("https://"):
        domain = domain[8:]
        
    # Remove path
    if "/" in domain:
        domain = domain.split("/")[0]
        
    return domain
