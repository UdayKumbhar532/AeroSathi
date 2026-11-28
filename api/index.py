"""
Vercel Serverless Function Entrypoint for AeroSathi API
Routes all API requests on Vercel's Python runtime.
"""

import sys
import os
import urllib.parse

# Ensure parent directory is in sys.path
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

import server

class handler(server.AeroSathiRequestHandler):
    """Vercel standard serverless HTTP handler."""

    def __init__(self, *args, **kwargs) -> None:
        """Safely initializes within Vercel's serverless environment."""
        try:
            super().__init__(*args, **kwargs)
        except Exception:
            pass

    def do_GET(self) -> None:
        """Handles serverless GET requests with URL rewrite resolution."""
        parsed = urllib.parse.urlparse(self.path)
        actual_path = self.headers.get("x-matched-path", parsed.path)

        # If routed to /api/index.py without sub-path, check query parameter
        if actual_path in ("/api/index.py", "/api/index", "/api", "/api/"):
            query = urllib.parse.parse_qs(parsed.query)
            endpoint = query.get("endpoint", ["status"])[0]
            actual_path = f"/api/{endpoint}"

        self.path = actual_path + ("?" + parsed.query if parsed.query else "")
        super().do_GET()

    def do_POST(self) -> None:
        """Handles serverless POST requests with URL rewrite resolution."""
        parsed = urllib.parse.urlparse(self.path)
        actual_path = self.headers.get("x-matched-path", parsed.path)

        if actual_path in ("/api/index.py", "/api/index", "/api", "/api/"):
            query = urllib.parse.parse_qs(parsed.query)
            endpoint = query.get("endpoint", ["chat"])[0]
            actual_path = f"/api/{endpoint}"

        self.path = actual_path + ("?" + parsed.query if parsed.query else "")
        super().do_POST()
