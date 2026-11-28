"""
Vercel Serverless Function Entrypoint for AeroSathi API
Imports AeroSathiRequestHandler and routes API calls seamlessly on Vercel Python runtime.
"""

import sys
import os

# Add parent directory to sys.path so server module is accessible
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

from server import AeroSathiRequestHandler

class handler(AeroSathiRequestHandler):
    """Vercel standard serverless HTTP handler."""
    pass
