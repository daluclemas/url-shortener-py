from url_shortener_object import URL_Shortener
from questionary import select, Style

custom_style = Style([("highlighted", "fg:#00ff00 underline"),
                      ("pointer", "fg:#00ff00 bold")])


def welcome_message():
  DISPLAY_MESSAGE = '\nWelcome to the Python CLI URL Shortener!\n'
  STEPS = [
      "1. Enter a long url (the url you want to shorten).",
      "2. Select customize or automatic to customize your url or let the system generate one.",
      "3. Click on the generated url. "
  ]
  print(DISPLAY_MESSAGE.upper())
  print("<=====================>\n")
  print(
      "This is a simple command-line interface (CLI) tool that allows you to shorten URLs. Please follow the steps below to get started:\n"
  )

  for step in STEPS:
    print(f'=> {step}\n')


# URL Shortener function


def initialize_url_shortener_class(url):
  url_shortener = URL_Shortener(url)
  return url_shortener


def url_shortener():
  welcome_message()

  # Enter the url
  long_url = input('Enter the URL: ')

  url_shortener = initialize_url_shortener_class(long_url)

  # validate URL
  while not url_shortener.validate_url():
    long_url = input('Enter the URL: ')
    url_shortener = initialize_url_shortener_class(long_url)

  url_shortener.print_url()
  print(f'\nORIGINAL URL: {long_url}\n')

  existing_url = url_shortener.return_existing_url_short_code(long_url)

  if existing_url:
    print(existing_url)
    return

  answer = select("How do you want to generate the url?",
                  choices=["Automatically", "Custom"],
                  pointer="👉",
                  style=custom_style).ask()

  if answer == "Custom":
    print(url_shortener.customize_url(long_url))
  else:
    print(url_shortener.automatic_generated_url(long_url))


url_shortener()
