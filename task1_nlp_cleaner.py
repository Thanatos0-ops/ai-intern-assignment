import re
import json
from collections import Counter

def clean_tickets(tickets):
    """
    Cleans helpdesk tickets by:
    1. Removing duplicate tickets.
    2. Removing invalid ticket IDs.
    3. Removing HTML tags.
    4.Stripping unnecessary whitespace.
    """

    seen_ticket_ids = set()
    cleaned_tickets = []

    for ticket in tickets:

        ticket_id = ticket.get('ticket_id')

        if ticket_id in seen_ticket_ids:
            continue

        seen_ticket_ids.add(ticket_id)


        query = ticket.get('query')

        if not isinstance(query, str) or not query.strip():
            continue

        query = re.sub(r'<[^>]+>', '', query)
        
        query = query.strip()

        if not query:
            continue

        cleaned_ticket = ticket.copy()
        cleaned_ticket['query'] = query

        cleaned_tickets.append(cleaned_ticket)

    return cleaned_tickets



STOPWORDS = {"the", "a", "how", "what", "after", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with", "by", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "do", "does", "did", "my", "i", "you"}


def preprocess_text(text):
    """
    Preprocesses the input text by:
    1. Converting to lowercase.
    2. Removing punctuation.
    3. Tokenization
    4. Removing stopwords.
    """

    text = text.lower()

    text = re.sub(r"[^a-zA-Z0-9\s]", "", text)

    tokens = text.split()

    tokens = [word for word in tokens if word not in STOPWORDS]

    return tokens


def analyze_tickets(cleaned_tickets):
    """
    Analyze cleaned tickets by:
    1. Caluclating category counts.
    2. finding the 5 most frequent keywords.

    Saves cleaned and tokenized tickets to a JSON.
    """

    category_counts = {}

    for ticket in cleaned_tickets:
        category = ticket.get('category')

        category_counts[category] = category_counts.get(category, 0) + 1


    all_tokens = []

    for ticket in cleaned_tickets:
        tokens = preprocess_text(ticket['query'])

        ticket['tokens'] = tokens

        all_tokens.extend(tokens)


    keyword_counts = Counter(all_tokens)

    top_keywords = keyword_counts.most_common(5)

    with open('data/cleaned_tickets.json', 'w', encoding='utf-8') as f:
        json.dump(cleaned_tickets, f, ensure_ascii=False, indent=4)


    print("\nCategory Counts:")
    print(category_counts)

    print("\nTop 5 Keywords:")
    print(top_keywords)

    print("\nCleaned and tokenized tickets saved to 'data/cleaned_tickets.json'.")


if __name__ == "__main__":

    with open("data/support_tickets.json", "r", encoding="utf-8") as file:
        tickets = json.load(file)

    cleaned_tickets = clean_tickets(tickets)

    analyze_tickets(cleaned_tickets)
