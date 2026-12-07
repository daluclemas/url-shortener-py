from urllib.parse import urlparse


class URL_Shortener:

  def __init__(self, url):
    self.url = url

# URL Validator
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

# Generate the unique id- (two functions, customize url or automatic)
  def customize_url(self, custom_url):
    pass

  def automatic_url_generation(self):
    pass

# Store the unique ID in the DB

# Return the URL

# Request the original URL when user visits the shortened url with the unique ID GET/ => Search the cache first for the ID. If found, it is a cache hit then return then redirect to the original url else, search the DB and store in cache and redirect the original url.


  def print_url(self):
    print(f"URL: {self.url}")

# Search cache for the unique id. if it exists it is a cache hit, return the original url. Else, search the DB and return the original url
