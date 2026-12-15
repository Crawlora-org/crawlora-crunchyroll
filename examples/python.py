import os

from crawlora_crunchyroll import CrunchyrollClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CrunchyrollClient(api_key=api_key) as client:
    search = client.search(q='One Piece', n=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
