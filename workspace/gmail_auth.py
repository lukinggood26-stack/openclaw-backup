#!/usr/bin/env python3
"""Complete Gmail OAuth flow programmatically."""

import json
import os
import sys
from urllib.parse import parse_qs, urlparse

# Check if we received an auth code
if len(sys.argv) > 1:
    # Get the authorization code from command line
    auth_code = sys.argv[1]
    
    print(f"Received authorization code: {auth_code[:20]}...")
    print("\nTo complete the OAuth flow, please provide:")
    print("1. The full callback URL from your browser after authorization")
    print("2. Or just the 'code' parameter from that URL")
    print("\nExample: python3 gmail_auth.py 'your-auth-code-here'")
else:
    print("Gmail OAuth Helper")
    print("==================")
    print("\n1. Visit this URL in your browser:")
    print("   https://accounts.google.com/o/oauth2/auth?access_type=offline&client_id=412962350802-r1vvapget79r4urt25vf6pbuk1cosaeg.apps.googleusercontent.com&redirect_uri=http://127.0.0.1:8085/oauth2/callback&response_type=code&scope=https://www.googleapis.com/auth/gmail.modify")
    print("\n2. After authorizing, you'll be redirected to a localhost URL")
    print("3. Copy the 'code' parameter from that URL")
    print("4. Run: python3 gmail_auth.py 'YOUR_CODE_HERE'")