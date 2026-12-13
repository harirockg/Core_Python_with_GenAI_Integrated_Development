import pytest
from app import get_operation

def test_demo1():
    # Test valid URLs
    assert get_operation("https://www.cisco.com") == "https"
    assert get_operation("ftp://internal-server") == "ftp"
    
    # Test invalid or malformed URL
    assert get_operation("invalid-url-string") == "invalid"
    
    # Test empty input
    assert get_operation("") == "invalid"