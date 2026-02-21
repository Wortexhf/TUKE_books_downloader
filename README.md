# 📚 Book Downloader

A script that automatically downloads books from a web viewer and converts them into a single PDF file.

## How it works

1. Opens a browser and navigates to the book URL
2. Downloads each page as an image directly from the server
3. Renames files in the correct order
4. Converts all pages into a single PDF file

## Installation

### Requirements
- Python 3.8+
- Google Chrome
- ChromeDriver (version must match your Chrome version)

### Dependencies

```bash
pip install selenium requests PyMuPDF
```

## Project structure

```
downloader_book/
│
├── main.py            # Entry point, run this
├── browser_logic.py   # Selenium logic, page navigation and image downloading
├── converter.py       # File renaming and PDF conversion
├── config.py          # Book URL (entered at runtime)
│
└── downloaded_books/  # Pages and final PDF are saved here
```

## Usage

```bash
python main.py
```

The script will ask for the book URL:

```
Enter the URL of the book: https://...
```

When finished, `final_document.pdf` will appear in the `downloaded_books` folder.

## Dependencies

| Library | Purpose |
|---------|---------|
| `selenium` | Browser automation, page navigation |
| `requests` | Downloading images from the server |
| `PyMuPDF` (`fitz`) | Converting images to PDF |