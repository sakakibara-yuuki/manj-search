#!/usr/bin/env python3
# vim:fenc=utf-8
#
# Copyright © 2026 sakakibara <sakakibara@organon>
#
# Distributed under terms of the MIT license.

import logging
import sys
import json
from .indexes import setup_man_pages_index, get_index_info

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    """CLI tool to manage MeiliSearch indexes."""
    if len(sys.argv) < 2:
        print("Usage: manj-search <command>")
        print("\nCommands:")
        print("  setup    - Setup man-pages index with proper settings")
        print("  info     - Show index information")
        sys.exit(1)

    command = sys.argv[1]

    if command == "setup":
        logger.info("Setting up man-pages index...")
        success = setup_man_pages_index()
        if success:
            print("✓ Successfully configured man-pages index")
            print("  - command is now filterable")
        else:
            print("✗ Failed to configure index")
            sys.exit(1)

    elif command == "info":
        info = get_index_info()
        if info:
            print(json.dumps(info, indent=2))
        else:
            print("✗ Failed to get index info")
            sys.exit(1)

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
