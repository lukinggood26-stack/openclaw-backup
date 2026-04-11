#!/usr/bin/env python3
"""Exchange OAuth authorization code for tokens."""

import json
import os
import urllib.request
import urllib.parse
import sys

# OAuth credentials
CLIENT_ID = "412962350802-r1vvapget79r4urt25vf6pbuk1cosaeg.apps.googleusercontent.com"
CLIENT_SECRET = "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"
REDIRECT_URI = "http://127.0.0.1:8085/oauth2/callback"

def exchange_code(auth_code):
    """Exchange authorization code for access and refresh tokens."""
    
    # Token endpoint
    url = "https://oauth2.googleapis.com/token"
    
    # Request data
    data = urllib.parse.urlencode({
        'code': auth_code,
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET,
        'redirect_uri': REDIRECT_URI,
        'grant_type': 'authorization_code'
    }).encode('utf-8')
    
    # Make request
    req = urllib.request.Request(url, data=data, method='POST')
    req.add_header('Content-Type', 'application/x-www-form-urlencoded')
    
    try:
        with urllib.request.urlopen(req) as response:
            tokens = json.loads(response.read().decode('utf-8'))
            return tokens
    except urllib.error.HTTPError as e:
        error_body = e.read().decode('utf-8')
        print(f"Error: {e.code} - {error_body}")
        return None

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 exchange_auth_code.py 'AUTHORIZATION_CODE'")
        print("\nGet the authorization code from the OAuth callback URL after authorizing in browser.")
        sys.exit(1)
    
    auth_code = sys.argv[1]
    print(f"Exchanging authorization code for tokens...")
    
    tokens = exchange_code(auth_code)
    
    if tokens:
        print("\n✓ Success! Tokens received:")
        print(f"  Access Token: {tokens.get('access_token', 'N/A')[:30]}...")
        print(f"  Refresh Token: {tokens.get('refresh_token', 'N/A')[:30]}..." if tokens.get('refresh_token') else "  Refresh Token: (not provided)")
        print(f"  Expires In: {tokens.get('expires_in', 'N/A')} seconds")
        
        # Save tokens
        os.makedirs(os.path.expanduser("~/.config/gogcli"), exist_ok=True)
        with open(os.path.expanduser("~/.config/gogcli/tokens.json"), 'w') as f:
            json.dump({
                "lukinggood26@gmail.com": {
                    "access_token": tokens.get('access_token'),
                    "refresh_token": tokens.get('refresh_token'),
                    "expiry": "2099-12-31T23:59:59Z"  # Placeholder
                }
            }, f, indent=2)
        
        print("\n✓ Tokens saved to ~/.config/gogcli/tokens.json")
    else:
        print("\n✗ Failed to exchange code for tokens")