from url_shortener_object import URL_Shortener
from questionary import select, Style
from flask import Flask, redirect
from threading import Thread
import webbrowser

app = Flask(__name__)

custom_style = Style([("highlighted", "fg:#00ff00 underline"),
                      ("pointer", "fg:#00ff00 bold")])


def start_server():
  app.run(host="127.0.0.1", port=5000, debug=False, use_reloader=False)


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


@app.route("/<short_code>")
def redirect_to_original_url(short_code):
  original_url = URL_Shortener.redirect_to_original_url(short_code)

  if not original_url:
    return "URL not found or expired", 404

  response = redirect(original_url, code=302)
  response.headers["Cache-Control"] = "no-store"

  return response


def url_shortener():
  welcome_message()

  long_url = input('Enter the URL: ')

  url_shortener = initialize_url_shortener_class(long_url)

  # validate URL
  while not url_shortener.validate_url():
    print("Invalid URL. Please try again.")
    long_url = input('Enter the URL: ').strip()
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

  result = ''

  if answer == "Custom":
    result = url_shortener.customize_url(long_url)
  elif answer == "Automatically":
    result = url_shortener.automatic_generated_url(long_url)
  else:
    return

  if result:
    print(f"SHORT URL: {result}")

    answer = select("Would you like to visit the shortened URL?",
                    choices=["Yes", "No"],
                    pointer="👉",
                    style=custom_style).ask()

    if answer == "Yes":
      webbrowser.open(result)


# CALL HERE

if __name__ == "__main__":

  server_thread = Thread(target=start_server, daemon=True)

  server_thread.start()

  url_shortener()

  input("\nPress Enter to stop the server and exit...")
