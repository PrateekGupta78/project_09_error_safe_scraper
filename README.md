# Error Safe Books Scraper

## Project Overview

This project is a professional Python web scraper designed to safely extract structured book data while handling scraping errors gracefully using try/except error handling.

The scraper collects book names, prices, and ratings from a website while preventing the program from crashing if any product data is missing or broken.

This project focuses on building defensive scraping workflows similar to real-world production scraping systems.

---

# Project Objective

The objective of this project was to understand how professional scrapers safely handle unexpected errors without stopping the entire scraping process.

This project demonstrates:
- Error-safe scraping workflows
- try/except handling
- Defensive scraping logic
- Structured data extraction
- Data cleaning
- CSV automation
- Professional scraping practices

---

# Website Used

Books to Scrape

https://books.toscrape.com/

This website was used for practicing safe scraping workflows and structured data extraction.

---

# Data Extracted

The scraper collects:

| Field | Description |
|---|---|
| Name | Full book title |
| Price | Product price |
| Rating | Product rating |

---

# Features

- Error-safe scraping using try/except
- Product name extraction
- Price extraction and cleaning
- Rating extraction
- Broken product skipping
- Structured CSV export
- Browser-like request headers
- Beginner-friendly workflow
- Defensive scraping architecture

---

# Technologies Used

- Python
- requests
- BeautifulSoup4
- pandas

---

# Project Structure

project_ws9_error_safe_scraper/
│
├── main.py
├── error_safe_books.csv
├── README.md
---

# Workflow

1. Send browser-like requests
2. Parse webpage HTML
3. Identify repeating product containers
4. Extract product information
5. Safely handle scraping errors
6. Skip broken products
7. Continue scraping remaining products
8. Store structured rows
9. Create pandas DataFrame
10. Export clean CSV dataset

---

# Error Handling Logic

The scraper uses Python try/except blocks to safely handle scraping failures.

Example:

try:

    name = product.h3.a["title"]

    price = product.find("p", class_="price_color").text

except:

    print("Skipped broken product")
This prevents the scraper from crashing when invalid or missing HTML elements are encountered.

---

# Data Cleaning

The project includes:
- Currency symbol cleaning
- Numeric price conversion
- Structured row formatting
- CSV export automation

---

# Output

The scraper generates a structured CSV file containing:

| Name | Price | Rating |
|---|---|---|
| A Light in the Attic | 51.77 | Three |
| Sharp Objects | 47.82 | Four |

---

# Skills Practiced

- Python Automation
- Web Scraping
- Error Handling
- try/except
- BeautifulSoup
- Request Headers
- HTML Inspection
- Structured Extraction
- Data Cleaning
- CSV Automation
- Debugging and Verification

---

# Key Learning Outcomes

This project helped strengthen:
- Understanding of error-safe scraping
- Defensive coding practices
- Safe extraction workflows
- Handling broken HTML elements
- Preventing scraper crashes
- Structured scraping pipelines
- Professional debugging mindset

---

# Future Improvements

Potential upgrades:
- Multi-page scraping
- Logging system
- Timeout handling
- Retry mechanisms
- Function-based architecture
- CLI support
- Excel export support
- Selenium integration

---

# Author

Prateek Gupta

Python Web Scraping & Data Automation Projects