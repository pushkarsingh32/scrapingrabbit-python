"""Python client for the ScrapingRabbit web data API: YouTube, TikTok, Instagram, X, Amazon, Google and SEO data."""
from .client import AsyncScrapingRabbit, ScrapingRabbit, ScrapingRabbitError

__version__ = "0.1.0"
__all__ = ["ScrapingRabbit", "AsyncScrapingRabbit", "ScrapingRabbitError", "__version__"]
