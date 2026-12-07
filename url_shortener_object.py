from urllib.parse import urlparse


class URL_Shortener:

  def __init__(self, url):
    self.url = url

  def get_original_url(self):
    print(f"URL: {self.url}")

  def validate_url(self):

    try:
      parsed_url = urlparse(self.url)

      if not parsed_url.hostname:
        return False

      parts = parsed_url.hostname.split(".")

      #
      return (parsed_url.scheme == "https" and all(parts) and len(parts) >= 2
              and parts[-1].isalpha() and len(parts[-1]) >= 2
              and not any(char.isspace() for char in parsed_url))
    except:
      return False
