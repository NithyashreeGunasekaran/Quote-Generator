# ✿ QuoteBloom
### A little more sunshine.

QuoteBloom is a colourful inspirational quote
generator built with Flask and SQLite.

Discover beautiful words, collect meaningful
thoughts and revisit your moments of inspiration.

## ✨ Features

- Colourful animated gradient interface
- Random inspirational quotes
- External API integration
- Copy and share functionality
- SQLite persistent database
- Duplicate quote prevention
- Latest 10 quotes history
- Friendly API failure messages
- Responsive mobile-friendly design

## 🎨 Colour Theme

- Candy Pink
- Lavender
- Peach
- Mint Green
- Butter Yellow
- Sky Blue

## 🛠 Technologies Used

- Python
- Flask
- SQLite
- Requests
- HTML5
- CSS3
- JavaScript

## 📂 Project Structure

```text
quote_generator/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── screenshots/
│   └── website.png
├── templates/
│   └── index.html
└── static/
    └── css/
        └── style.css
```

## 🔗 API

https://dummyjson.com/quotes/random

The Flask backend fetches quotes with
a five-second timeout.

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/NithyashreeGunasekaran/quote-generator.git
```

Open the project:

```bash
cd quote-generator
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open:

http://127.0.0.1:5000

## 🗄 Database

SQLite automatically creates the history table.

| Column | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| quote | TEXT | Quote content |
| author | TEXT | Author name |
| fetched_at | TEXT | UTC timestamp |

A UNIQUE constraint prevents duplicate
quote and author combinations.

The latest 10 quotes are displayed.
History survives a local server restart.

## ⚠ Error Handling

If the API fails or exceeds the timeout,
a friendly message appears while existing
quote history remains available.

## 📸 Website Preview

![QuoteBloom Website](screenshots/website.png)

## 🌸 Author

A little project made for curious minds.