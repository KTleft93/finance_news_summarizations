import os
from dotenv import load_dotenv
from finlight_client import (
    FinlightClient,
    FinlightApiError,
    FinlightError
)

load_dotenv()

client = FinlightClient(
    api_key=os.environ["FINLIGHT_API"],
    timeout=30.0
)


def get_finlight_news(query="SPY", limit=10):
    """
    Fetch recent financial news from Yahoo Finance.
    """
    try:
        response = client.articles.search(
            query=query,
            sources=["finance.yahoo.com"],
            languages=["en"],
            order="desc",
            order_by="publishedAt",
            limit=limit
        )

        return response.articles

    except FinlightApiError as e:
        print(f"HTTP status: {e.status}")
        print(f"Error code: {e.code}")
        print(f"Details: {e.detail}")
        print(f"Request ID: {e.request_id}")
        raise

    except FinlightError as e:
        print(f"Finlight error: {e}")
        raise
