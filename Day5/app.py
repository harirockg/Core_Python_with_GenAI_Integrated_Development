from urllib.parse import urlparse

def get_operation(url):
    """
    Parses the URL and returns the scheme (protocol) 
    or 'invalid' if the scheme is missing.
    """
    parsed_url = urlparse(url)
    if not parsed_url.scheme:
        return "invalid"
    return parsed_url.scheme