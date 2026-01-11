from .cli import main
from .client import get_client
from .indexes import setup_man_pages_index, get_index_info

__all__ = ["main", "get_client", "setup_man_pages_index", "get_index_info"]
