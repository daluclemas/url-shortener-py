from urllib.parse import urlparse
from helpers import Helpers
from questionary import text, Style

custom_style = Style([("frame.border", "fg:#00D084"),
                      ("question", "fg:#ffffff bold"),
                      ("answer", "fg:#00D084 bold"),
                      ("qmark", "fg:#00D084 bold")])


class URL_Shortener:

  helpers = Helpers()
  BASE_URL = "http://localhost:5000"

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

  def return_existing_url_short_code(self, url):
    url_exists = self.helpers.find_existing_url(url)

    if url_exists:
      return f'{self.BASE_URL}/{url_exists["short_code"]}'
    else:
      return None

# Generate the unique id- (two functions, customize url or automatic)
# Store the unique ID in the DB
# Return the URL

  def customize_url(self, custom_url):
    # first enter custom code
    users_choice = text(
        "Enter your custom short code (it must be 7 characters long): ",
        show_frame=True,
        style=custom_style,
        validate=lambda text: text.isalnum() and len(text) <= 7).ask()

    if users_choice is None:
      return None

    generated_code = self.helpers.push_custom_code(short_code=users_choice,
                                                   url=custom_url)

    if generated_code is None:
      return None

    return f'{self.BASE_URL}/{generated_code}'

  def automatic_generated_url(self, custom_url):

    generated_code = self.helpers.generate_uniqueID(custom_url)

    return f'{self.BASE_URL}/{generated_code}'


# Request the original URL when user visits the shortened url with the short_code GET/ => Search the cache first for the short_code. If found, it is a cache hit then return then redirect to the original url else, search the DB and store in cache and redirect the original url.

# Search cache for the short_code. if it exists it is a cache hit, return the original url. Else, search the DB and return the original url

  def print_url(self):
    print(f"URL: {self.url}")

  @classmethod
  def redirect_to_original_url(cls, shortened_url):
    original_url = cls.helpers.retrieve_original_url(shortened_url)

    print(original_url)
    return original_url
