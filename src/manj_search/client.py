#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyright © 2026 sakakibara <sakakibara@organon>
#
# Distributed under terms of the MIT license.

import os
import meilisearch

_client: meilisearch.Client | None = None


def get_client() -> meilisearch.Client:
    """Get or create a singleton MeiliSearch client."""
    global _client
    if _client is None:
        host = os.getenv("MEILI_HOST", "http://search:7700")
        master_key = os.getenv("MEILI_MASTER_KEY")
        _client = meilisearch.Client(host, master_key)
    return _client
