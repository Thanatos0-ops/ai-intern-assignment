
import requests
import logging


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


API_URL = "https://jsonplaceholder.typicode.com/posts"


def get_mock_documents():
    """
    Return two mock documents when the API request fails.
    """
    logger.warning("Using mock documents as fallback.")

    return [
        {
            "doc_id": 1,
            "title": "Mock Document 1",
            "content": "This is a sample mock document.",
            "word_count": 6
        },
        {
            "doc_id": 2,
            "title": "Mock Document 2",
            "content": "This is another sample mock document.",
            "word_count": 7
        }
    ]


def fetch_posts():
    """
    Fetch the first five posts from JSONPlaceholder
    and transform them into the required document format.
    """
    logger.info("Starting API request...")

    try:
        response = requests.get(API_URL, timeout=10)

        # Raise an exception for unsuccessful HTTP status codes
        response.raise_for_status()

        posts = response.json()

        documents = []

        # Process only the first five posts
        for post in posts[:5]:

            body = post["body"]

            document = {
                "doc_id": post["id"],
                "title": post["title"].strip(),
                "content": body.replace("\n", " ").strip(),
                "word_count": len(body.split())
            }

            documents.append(document)

        logger.info("Successfully fetched and processed %d posts.", len(documents))

        return documents

    except requests.exceptions.Timeout:
        logger.error("API request timed out.")

    except requests.exceptions.ConnectionError:
        logger.error("Could not connect to the API.")

    except requests.exceptions.HTTPError as error:
        logger.error("HTTP error occurred: %s", error)

    except requests.exceptions.RequestException as error:
        logger.error("API request failed: %s", error)

    except (ValueError, KeyError, TypeError) as error:
        logger.error("Could not process API response: %s", error)

    return get_mock_documents()


if __name__ == "__main__":
    documents = fetch_posts()

    print("\nRetrieved Documents:")

    for document in documents:
        print(document)
