
# Quote Generator with History

A web-based Quote Generator built using Python, Flask, SQLite, HTML, CSS and JavaScript.

Users can fetch random quotes from an external API, view the author and see their recent quote history.

## Features

- Fetches random quotes from DummyJSON API.
- Displays quote text and author.
- Saves quotes in SQLite database.
- Shows the latest 10 quotes.
- Prevents duplicate quotes.
- Handles API failures with a friendly message.
- Preserves history after server restart.

## Technologies Used

- Python
- Flask
- SQLite
- Requests
- HTML
- CSS
- JavaScript

## Project Structure

```text
QuoteGenerator/
│
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
  └── index.html

```

## Installation and Setup

1. Clone the repository:

```bash
git clone [YOUR_GITHUB_REPOSITORY_LINK](https://github.com/gkradhika145-source/QuoteGenerator)
```

2. Open the project folder:

```bash
cd QuoteGenerator
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Flask server:

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000
```

## API Used

DummyJSON Random Quotes API:

https://dummyjson.com/quotes/random

## Database

SQLite stores:

- Quote text
- Author name
- Fetch date and time

A UNIQUE constraint prevents duplicate quotes.

## Application Screenshot

![Quote Generator](screenshot.png)

## Author

Created as part of an internship project.
