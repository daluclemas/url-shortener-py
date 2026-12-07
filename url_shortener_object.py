from urllib.parse import urlparse


class URL_Shortener:

  def __init__(self, url):
    self.url = url

  def get_original_url(self):
    print(f"URL: {self.url}")

  def validate_url(self):

    try:
      parsed_url = urlparse(self.url)
      return (parsed_url.scheme == "https" and bool(parsed_url.hostname)
              and not any(char.isspace() for char in parsed_url))
    except:
      return False
