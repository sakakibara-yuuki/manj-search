#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyright © 2026 sakakibara <sakakibara@organon>
#
# Distributed under terms of the MIT license.

import logging
import os
from .client import get_client

logger = logging.getLogger(__name__)

# Index name
MAN_PAGES_INDEX = "man-pages"

# Index settings
MAN_PAGES_SETTINGS = {
    "filterableAttributes": [
        "distro",
        "version",
        "section",
        "command",  # Make command filterable
    ],
    "searchableAttributes": [
        "command",
        "content",
        "section",
        "distro",
    ],
    "sortableAttributes": [
        "command",
        "section",
    ],
    "displayedAttributes": [
        "id",
        "command",
        "section",
        "distro",
        "version",
        "languages",
        "path",
        "content",
    ],
    "embedders": {
        "man-gemini": {
            "source": "rest",
            "dimensions": 3072,
            "documentTemplate": "Command: {{doc.command}}\nSection: {{doc.section}}\nDescription: {{doc.description}}",
            "headers": {
                "Content-Type": "application/json",
                "x-goog-api-key": os.getenv("GEMINI_API_KEY", ""),
            },
            "url": "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:batchEmbedContents",
            "request": {
                "requests": [
                    {
                        "model": "models/gemini-embedding-001",
                        "content": {"parts": [{"text": "{{text}}"}]},
                    },
                    "{{..}}",
                ]
            },
            "response": {
                "embeddings": [
                    {"values": "{{embedding}}"},
                    "{{..}}",
                ]
            },
        }
    },
}


def setting_ai_powered_search():

    #  TODO: これ意味ある？
    doc_template = "This is a man-pages about '{{doc.command}}'. overview is '{{doc.description}}'"

    return {
        "gemini": {
            "source": "rest",
            "dimensions": 3072,
            "documentTemplate": doc_template,
            "headers": {
                "Content-Type": "application/json",
                "x-goog-api-key": os.getenv("GEMINI_API_KEY"),
            },
            "url": "https://generativelanguage.googleapis.com/v1beta/models/gemini-embedding-001:batchEmbedContents",
            "request": {
                "requests": [
                    {
                        "model": "models/gemini-embedding-001",
                        "content": {"parts": [{"text": "{{text}}"}]},
                    },
                    "{{..}}",## TODO: how to use it ?
                ]
            },
            "response": {
                "embeddings": [
                    {"values": "{{embedding}}"},
                    "{{..}}"## TODO: how to use it ?
                ]
            },
        }
    }


def setup_man_pages_index():
    """Create or update the man-pages index with proper settings."""
    client = get_client()

    try:
        # Get or create index
        index = client.index(MAN_PAGES_INDEX)
        logger.info(f"Index '{MAN_PAGES_INDEX}' already exists")
    except Exception:
        # Create index if it doesn't exist
        client.create_index(MAN_PAGES_INDEX, {"primaryKey": "id"})
        index = client.index(MAN_PAGES_INDEX)
        logger.info(f"Created index '{MAN_PAGES_INDEX}'")

    # Update settings
    task = index.update_settings(MAN_PAGES_SETTINGS)
    logger.info(f"Updating index settings, task uid: {task.task_uid}")

    # Wait for task to complete
    client.wait_for_task(task.task_uid)
    task_status = client.get_task(task.task_uid)

    if task_status.status == "succeeded":
        logger.info(f"Successfully updated settings for '{MAN_PAGES_INDEX}'")
        return True
    else:
        logger.error(f"Failed to update settings: {task_status}")
        return False


def get_index_info():
    """Get information about the man-pages index."""
    client = get_client()

    try:
        index = client.index(MAN_PAGES_INDEX)
        stats = index.get_stats()
        settings = index.get_settings()

        return {
            "index": MAN_PAGES_INDEX,
            "documents": stats.number_of_documents,
            "indexing": stats.is_indexing,
            "settings": {
                "filterableAttributes": settings["filterableAttributes"],
                "searchableAttributes": settings["searchableAttributes"],
                "sortableAttributes": settings["sortableAttributes"],
            },
        }
    except Exception as e:
        logger.error(f"Failed to get index info: {e}")
        return None
