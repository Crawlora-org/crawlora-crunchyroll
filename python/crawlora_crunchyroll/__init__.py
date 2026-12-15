"""Typed Crunchyroll client for the Crawlora hosted API."""

from .platform import CrunchyrollClient, AsyncCrunchyrollClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = CrunchyrollClient
AsyncClient = AsyncCrunchyrollClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Crunchyroll'
PLATFORM = 'crunchyroll'
CONTRACT_REVISION = 'sha256:ba2e1168ceb5283c28b0077013290f6b4a9909c028cf764df2e1f6af1d22aa71'

__all__ = [
    "CrunchyrollClient", "AsyncCrunchyrollClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
