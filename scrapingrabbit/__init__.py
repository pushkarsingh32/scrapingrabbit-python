"""Python client for the ScrapingRabbit web data API: YouTube, TikTok, Instagram, X, Amazon, Google and SEO data."""
from importlib.metadata import PackageNotFoundError, version

from ._methods import ENDPOINTS
from .client import AsyncScrapingRabbit, ScrapingRabbit, ScrapingRabbitError

try:
    __version__ = version("scrapingrabbit")  # one source of truth: pyproject.toml
except PackageNotFoundError:  # running from a source checkout that is not installed
    __version__ = "0.0.0"

__all__ = ["ScrapingRabbit", "AsyncScrapingRabbit", "ScrapingRabbitError", "ENDPOINTS", "__version__"]
