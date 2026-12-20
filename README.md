# CLI URL Shortener

**Developer:** Anukam Chidalu Clemas

## 1. Introduction

A simple command-line URL shortener built with Python. The application allows users to convert long URLs into shorter, more manageable links.

This project explores some of the fundamental concepts behind URL shortening systems: short code generation, data storage, unique identifiers, caching, and URL retrieval. I built this project to understand better, how URL shorteners work and to put some of the system design concepts I have been learning into practice. Instead of using an external URL shortening service, I wanted to understand how to generate short codes, store URLs, handle collisions, and redirect users to the original URL.

### Features

- Perform basic URL validation before shortening URLs.
- Automatically generate short codes using Base62 encoding.
- Allow users to create custom short codes.
- Check if an original URL has already been shortened.
- Check for duplicate short codes.
- Store and retrieve URLs.
- Cache retrieved URLs to avoid repeated database lookups.
- Redirect users to their original URLs using Flask.
- Provide an interactive command-line interface.

### Technologies Used

| Technology          | Purpose                                  |
| ------------------- | ---------------------------------------- |
| Python              | The main programming language            |
| Flask               | Handles HTTP requests and redirects      |
| Questionary         | Creates interactive command-line prompts |
| urllib.parse        | Parses URLs for validation               |
| Threading           | Runs the web server in the background    |
| Webbrowser          | Opens shortened URLs in the browser      |
| Virtual Environment | Keeps project dependencies isolated      |

## 2. How to Run the Application

### Requirements

Before running this project, make sure you have the following installed:

- Python 3
- pip
- Git (if you want to clone the repository)

### Step 1: Clone the Repository

Clone or download this repository and open the project folder in your terminal.

### Step 2: Create a Virtual Environment

A virtual environment allows you to install packages for a particular Python project without affecting other Python projects on your computer.

Run the following command:

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

On Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

On Windows Git Bash:

```bash
source venv/Scripts/activate
```

### Step 4: Install the Dependencies

This project uses Flask and Questionary.

To install all the required dependencies, run:

```bash
pip install -r requirements.txt
```

Alternatively, you can install the main dependencies directly:

```bash
pip install flask questionary
```

The other modules used in this project are already included in Python.

### Step 5: Run the Application

```bash
python index.py
```

The application starts a local Flask server on port 5000 and displays the command-line interface.

### Step 6: Shorten a URL

Enter the URL you want to shorten.

```text
Enter the URL: https://www.google.com
```

Select how you want your short code to be generated.

```text
How do you want to generate the url?

👉 Automatically
   Custom
```

If you select Automatically, the application generates a short code for you.

If you select Custom, you can enter your preferred short code. The code must contain only letters and numbers and must not exceed seven characters.

```text
Enter your custom short code: google
```

The application returns the shortened URL.

```text
ORIGINAL URL: https://www.google.com

SHORT URL: http://localhost:5000/google
```

You can copy the shortened URL and paste into your browser's address bar or choose to open it directly from the CLI.

The application must remain running for the shortened URL to work.

## 3. System Design

### 3.1 How URL Shorteners Work

A URL shortener converts a long URL into a shorter link.

For example:

Original URL:

```text
https://www.google.com
```

Shortened URL:

```text
http://localhost:5000/google
```

The original URL is not actually modified.

Instead, the application creates a short code and stores it alongside the original URL.

When someone visits the shortened URL, the application uses the short code to find the original URL and redirects the person to it.

### 3.2 System Requirements

Before building the application, I identified the main things the system should be able to do.

#### Functional Requirements

Functional requirements describe what the application should do.

- Allow users to enter a URL.
- Validate the URL before shortening it.
- Generate a short code automatically.
- Allow users to enter a custom short code.
- Check if a URL has already been shortened.
- Prevent duplicate short codes.
- Retrieve the original URL using a short code.
- Redirect users to the original URL.
- Cache retrieved URLs to reduce repeated database lookups.

#### Non-Functional Requirements

Non-functional requirements describe how the application should behave.

- The application should be easy to use.
- Short codes should not be assigned to multiple URLs.
- Frequently requested URLs should be retrieved quickly.
- The code should be easy to read and maintain.

These requirements are the design goals for this project, rather than guarantees for a production system.

### 3.3 System Architecture

The application consists of four main parts:

1. Command-line interface
2. Flask web server
3. Simulated database
4. Simulated cache

The command-line interface allows users to shorten URLs.

The Flask server handles requests from the browser when someone visits a shortened URL.

Both parts of the application use the same Helpers instance to access the stored URLs and cache.

```mermaid
flowchart TD
    A[Command-Line Interface] --> C[URL Shortener]
    B[Browser] --> D[Flask Server]
    D --> C
    C --> E[Helpers]
    E --> F[Cache - Python Dictionary]
    E --> G[Database - Python List]
```

### 3.4 URL Generation Strategy

The application provides two ways to generate short codes.

#### Automatic Short Code Generation

For automatic short code generation, I used a combination of an incremental ID and Base62 encoding.

An incremental ID is a number that increases as new records are created.

For example:

| ID  | Original URL                                 |
| --- | -------------------------------------------- |
| 1   | [https://google.com](https://google.com)     |
| 2   | [https://facebook.com](https://facebook.com) |
| 3   | [https://github.com](https://github.com)     |

Instead of using large numbers directly as short codes, the application converts the numbers to Base62.

#### What is Base62?

Base62 is a number system that uses 62 characters.

These characters include:

- 10 numbers: 0-9
- 26 uppercase letters: A-Z
- 26 lowercase letters: a-z

```python
characters = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
```

Each character has a position in the string.

For example:

| Number | Base62 Character |
| -----: | ---------------- |
|      0 | 0                |
|      9 | 9                |
|     10 | A                |
|     35 | Z                |
|     36 | a                |
|     61 | z                |

Base62 allows us to represent large numbers using fewer characters.

| Original Number | Base62 Code |
| --------------: | ----------- |
|              10 | A           |
|              61 | z           |
|              62 | 10          |
|             125 | 21          |
|            1000 | G8          |
|         1000000 | 4C92        |

For example, instead of using:

```text
http://localhost:5000/1000000
```

The application can generate:

```text
http://localhost:5000/4C92
```

An important thing to understand is that Base62 does not convert the original URL itself.

It converts the numerical ID assigned to the URL into a shorter representation.

#### Custom Short Code Generation

Users can also create their own short codes.

For example, a user shortening a Google URL might prefer to use `google` instead of an automatically generated code.

```text
http://localhost:5000/google
```

The application checks that the custom code:

- Is not empty.
- Contains only letters and numbers.
- Does not exceed seven characters.
- Has not already been used.

If the code already exists, the application does not create another record using that code.

### 3.5 Data Storage

For this project, I used a Python list to simulate a database.

I chose a list because I wanted to focus on understanding the logic behind URL shortening before introducing an actual database.

Each URL is stored as a Python dictionary inside the list.

```python
self.db = [
    {
        "id": 1,
        "short_code": "google",
        "original_url": "https://www.google.com",
        "is_active": True
    }
]
```

Each record contains four properties:

| Property     | Description                                     |
| ------------ | ----------------------------------------------- |
| id           | The numerical identifier assigned to the record |
| short_code   | The code used in the shortened URL              |
| original_url | The URL entered by the user                     |
| is_active    | Indicates whether the shortened URL is active   |

The database is stored in memory, which means the data is lost when the application stops running.

### 3.6 Handling Duplicate URLs

Deduplication means identifying and avoiding duplicate records.

Before generating a new short code, the application checks whether the original URL already exists in the simulated database.

If a matching record exists, the application returns its existing short code instead of creating a new record.

The function also reactivates an existing record if it is inactive.

The deduplication logic is implemented in the Helpers class. However, the current CLI processes one URL per application run, and stored data is lost when the application exits.

### 3.7 Collision Prevention

A collision happens when two different URLs are assigned the same short code.

For example:

| Original URL                                 | Short Code |
| -------------------------------------------- | ---------- |
| [https://google.com](https://google.com)     | abc123     |
| [https://facebook.com](https://facebook.com) | abc123     |

If someone visits `abc123`, the application would not know which URL they want to visit.

Although Base62 produces different codes for different numbers, custom short codes can still conflict with automatically generated codes.

For this reason, the application checks whether a short code already exists before storing it.

When automatically generating a short code, the application tries another number if the generated code is already taken.

When creating a custom short code, the application rejects the code if it already exists.

### 3.8 Caching

A cache is a temporary storage location that helps an application retrieve data quickly.

I used a Python dictionary to simulate a cache.

```python
self.cache = {
    "google": "https://www.google.com"
}
```

The short code is the dictionary key, and the original URL is its value.

I used a dictionary because retrieving a value using its key takes O(1) time on average.

Searching through a list, on the other hand, takes O(n) time in the worst case because the application may need to check every record.

The application uses a caching strategy called Cache-Aside, also known as Lazy Loading.

When a user visits a shortened URL, the application:

1. Checks the cache for the short code.
2. Returns the original URL if it exists in the cache.
3. Searches the database if it does not exist in the cache.
4. Stores the original URL in the cache if it is found in the database.
5. Returns the original URL.

A cache hit happens when the requested data is found in the cache.

A cache miss happens when the requested data is not found in the cache.

```mermaid
flowchart TD
    A[User visits shortened URL] --> B[Extract short code]
    B --> C{Found in cache?}
    C -->|Yes| D[Return original URL]
    C -->|No| E[Search database]
    E --> F{Active URL found?}
    F -->|Yes| G[Store URL in cache]
    G --> D
    F -->|No| H[Return 404 error]
    D --> I[Redirect user]
```

The next time the same shortened URL is visited, the application can retrieve it directly from the cache without searching the database again.

### 3.9 URL Redirection

Generating a short code is only one part of building a URL shortener.

The shortened URL must also work when someone visits it.

To achieve this, I used Flask to create a local web server.

Flask listens for HTTP requests on port 5000.

When someone visits a shortened URL such as:

```text
http://localhost:5000/google
```

The browser sends a GET request to the Flask server.

The Flask server extracts the short code from the URL and uses it to retrieve the original URL.

If the original URL is found, Flask returns an HTTP 302 redirect.

A 302 redirect tells the browser to temporarily go to another URL.

If the short code does not exist, the application returns a 404 response.

A 404 response means that the requested resource could not be found.

### 3.10 Background Threading

The application needs to perform two tasks:

- Display the command-line interface.
- Keep the Flask server running so it can receive HTTP requests.

If Flask runs directly in the main part of the program, it blocks the application from continuing to the command-line interface.

To solve this, I used Python's threading module.

Threading allows different tasks to run within the same program.

In this project, the Flask server runs in a background thread while the main thread handles the command-line interface.

This allows users to generate shortened URLs while the server remains available to handle requests.

The server stops when the main application exits.

## 4. Project Structure

```text
cli-url-shortener/
│
├── index.py
├── url_shortener_object.py
├── helpers.py
├── requirements.txt
└── README.md
```

| File | Responsibility |
| --- | --- |
| index.py | Handles the command-line interface and Flask server |
| url_shortener_object.py | Handles URL validation and shortening operations |
| helpers.py | Handles data storage, Base62 encoding, caching, and URL retrieval |
| requirements.txt | Lists the Python packages required to run the application |
| README.md | Contains the project documentation |

I separated the application into different files to make the code easier to understand and maintain.

## 5. Implementation

### 5.1 Helpers Class

The Helpers class contains the main logic for storing and retrieving URLs.

It also contains the simulated database, cache, and ID counter.

#### `__init__()`

Initializes the database, cache, and counter.

```python
self.db = []
self.cache = {}
self.next_id = 1
```

#### `find_existing_url()`

Searches the database to determine whether the original URL has already been shortened.

If an existing record is found, it returns that record.

Otherwise, it returns None.

#### `short_code_exists()`

Checks whether a short code already exists in the database.

It returns True if the code exists and False if it does not.

This function is used to prevent short code collisions.

#### `encode_base62()`

Converts a numerical ID into a Base62 representation.

The function uses modulo and floor division to perform the conversion.

Modulo (`%`) returns the remainder after division.

Floor division (`//`) returns the whole number result of a division.

For example:

```python
125 % 62
# 1

125 // 62
# 2
```

Using these operations, the function converts the number into a Base62 code.

#### `generate_uniqueID()`

Generates an ID and converts it into a short code using Base62 encoding.

It checks whether the generated code already exists.

If it does, the function tries another number.

Once an available code is found, the function stores the URL and returns the short code.

#### `push_custom_code()`

Allows users to store a URL using their preferred short code.

Before storing the URL, it checks whether the requested code is already taken.

If the code exists, the function returns None.

Otherwise, it stores the URL and returns the custom code.

#### `retrieve_original_url()`

Retrieves the original URL using a short code.

It checks the cache first.

If the code is not found in the cache, it searches the database for an active record.

If the record is found, it stores the URL in the cache and returns it.

Otherwise, it returns None.

### 5.2 URL_Shortener Class

The URL_Shortener class handles operations related to the URL entered by the user.

#### `__init__()` for `URL_Shortener`

Receives and stores the original URL entered by the user.

#### `validate_url()`

Performs basic checks on the URL entered by the user.

The function checks whether the URL uses HTTPS and contains a hostname with non-empty domain parts and an alphabetic ending.

This is a simplified validation method. It does not detect every incorrectly formatted URL or check whether the website actually exists.

#### `return_existing_url_short_code()`

Calls the `find_existing_url()` helper function to check whether the URL has already been shortened.

If an existing record is found, it returns the complete shortened URL.

#### `customize_url()`

Displays a Questionary text prompt that allows the user to enter a custom short code.

It calls the `push_custom_code()` helper function to store the URL.

#### `automatic_generated_url()`

Calls the `generate_uniqueID()` helper function to generate a short code automatically.

It combines the base URL and the generated short code to create the shortened URL.

#### `redirect_to_original_url()`

Calls the `retrieve_original_url()` helper function to retrieve the original URL.

This method uses the `@classmethod` decorator.

A class method can be called directly from a class without creating a new instance of that class.

This is useful because the Flask server does not need to create a new URL_Shortener object just to retrieve an existing URL.

#### `print_url()`

Displays the original URL entered by the user.

### 5.3 Main Application

The main application connects the command-line interface, URL_Shortener class, and Flask server.

#### `welcome_message()`

Displays a welcome message and instructions explaining how to use the application.

#### `initialize_url_shortener_class()`

Creates an instance of the URL_Shortener class using the URL entered by the user.

#### `start_server()`

Starts the Flask server on the local computer using port 5000.

#### `url_shortener()`

Handles the main command-line application flow.

It allows the user to:

1. Enter a long URL.
2. Validate the URL.
3. Check whether the URL already exists.
4. Select automatic or custom short code generation.
5. Receive a shortened URL.
6. Choose whether to open the shortened URL in the browser.

#### Flask `redirect_to_original_url()`

This function handles GET requests made to the Flask server.

```python
@app.route("/<short_code>")
def redirect_to_original_url(short_code):
```

Flask extracts the short code from the requested URL and passes it to the function.

The function retrieves the original URL and returns a 302 redirect.

If the URL is not found, it returns a 404 response.

### 5.4 How the Functions Work Together

When a user shortens a URL:

```mermaid
flowchart TD
    A[User enters URL] --> B[Validate URL]
    B --> C{Valid?}
    C -->|No| A
    C -->|Yes| D{URL already exists?}
    D -->|Yes| H[Return existing short URL]
    D -->|No| E{Generation method}
    E -->|Automatic| F[Generate ID and encode using Base62]
    E -->|Custom| G[Enter custom code]
    F --> I[Store URL and short code]
    G --> J{Code available?}
    J -->|Yes| I
    J -->|No| K[Reject custom code]
    I --> L[Return shortened URL]
```

When a user visits a shortened URL, Flask receives the request, retrieves the original URL using the Helpers class, and redirects the browser.

This separation allows each part of the application to have its own responsibility.

## 6. Limitations and Future Improvements

This project was built to help me understand the basic concepts behind URL shortening systems.

It is not intended to be a production-ready URL shortener.

### Current Limitations

- The database is simulated using a Python list.
- The cache is simulated using a Python dictionary.
- URLs and cached data are lost when the application stops running.
- The shortened URLs only work on the local computer while the Flask server is running.
- URL validation is basic and does not verify whether a website exists.
- URL expiration and cache invalidation are not implemented.
- The current ID counter is not guaranteed to produce unique numerical IDs after collision retries.
- The application is not designed to handle multiple users or large amounts of traffic.
- The Flask development server is intended for local development and testing.
- The current CLI processes one URL per application run.
- The URL validation method does not detect every incorrectly formatted URL.

### Future Improvements

Some improvements that could be added in the future include:

- Use SQLite or PostgreSQL for permanent data storage.
- Use Redis for caching.
- Improve ID generation and enforce uniqueness at the database level.
- Allow users to deactivate or delete shortened URLs.
- Implement cache invalidation.
- Add URL expiration dates.
- Add analytics to track how often shortened URLs are visited.
- Add automated tests.
- Deploy the application so shortened URLs can be accessed publicly.
- Allow users to shorten multiple URLs without restarting the application.

These improvements are not part of the current version.

## 7. Conclusion

Building this project helped me understand that a URL shortener involves more than generating a random string and attaching it to a domain name.

I learned how to use Base62 encoding, generate short codes, handle collisions, avoid duplicate records, and retrieve data using a caching strategy.

I also learned how to use Flask to handle HTTP requests and redirect users, and how threading allows a web server and a command-line interface to run within the same application.

Although this is a small project, it gave me an opportunity to implement some of the system design concepts I have been learning and understand how they work together.

My main goal was to understand the logic behind a URL shortening system rather than build a production-ready service with every possible feature.
