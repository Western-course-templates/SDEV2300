"""Container health check: exit 0 if the app answers /health, otherwise exit 1."""

import os
import sys
import urllib.request

url = f"http://localhost:{os.environ.get('PORT', '8000')}/health"
try:
    with urllib.request.urlopen(url, timeout=3) as response:
        sys.exit(0 if response.status == 200 else 1)
except OSError:
    sys.exit(1)
