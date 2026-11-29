# AI Intern Take-Home Assignment

A Python-based assignment demonstrating fundamental skills in Natural Language Processing (NLP), REST API integration, error handling, Retrieval-Augmented Generation (RAG), prompt engineering, and AI safety.

## Project Overview

This project consists of three parts:

- **Part 1 – NLP Cleaner:** Cleans customer support tickets, preprocesses text, analyzes ticket categories and frequent keywords, and saves the processed data as JSON.
- **Part 2 – API Client:** Fetches posts from JSONPlaceholder, transforms the API response into a structured document format, and handles request failures using logging and fallback mock data.
- **Part 3 – AI Case Study:** Explores prompt engineering, RAG document chunking, and practical approaches to mitigating prompt injection attacks.

## Project Structure

```text
ai-intern-assignment/
│
├── data/
│   ├── support_tickets.json
│   └── cleaned_tickets.json
│
├── task1_nlp_cleaner.py
├── task2_api_client.py
├── ANSWERS.md
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies Used

- **Python 3:** Main programming language.
- **Requests:** Sending HTTP requests and handling API responses.
- **Regular Expressions (re):** Removing HTML tags and unwanted characters.
- **Collections (Counter):** Counting frequent keywords.
- **JSON:** Reading and writing structured data.
- **Logging:** Recording API request status and errors.

## Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd ai-intern-assignment
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux/macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

### Part 1: NLP Cleaner

Make sure the input file `data/support_tickets.json` exists.

Run:

```bash
python task1_nlp_cleaner.py
```

**Features:**

- Removes duplicate tickets based on `ticket_id`.
- Filters tickets with missing or empty queries.
- Removes HTML tags and unnecessary whitespace.
- Converts text to lowercase.
- Removes punctuation and special characters.
- Tokenizes text into individual words.
- Removes common English stopwords.
- Counts valid tickets by category.
- Displays the five most frequent keywords.
- Saves cleaned and tokenized records to `data/cleaned_tickets.json`.

### Part 2: API Client

Run:

```bash
python task2_api_client.py
```

**Features:**

- Sends a GET request to the JSONPlaceholder API.
- Retrieves the first five posts.
- Transforms each post into a structured document containing:
  - `doc_id`
  - `title`
  - `content`
  - `word_count`
- Uses a 10-second request timeout.
- Handles connection, timeout, HTTP, and response-processing errors.
- Logs request status and failures.
- Returns two mock documents if the API request fails.

### Part 3: AI Case Study

Refer to `ANSWERS.md` for the three written scenarios:

- Prompt Engineering for an HR Policy Assistant.
- RAG Document Chunking and Overlap.
- Prompt Injection Attacks and AI Safety Guardrails.

