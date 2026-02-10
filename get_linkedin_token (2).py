#!/usr/bin/env python3
"""
LinkedIn OAuth Token Generator
Helper script to get your LinkedIn access token
"""

import requests
from urllib.parse import urlencode, parse_qs, urlparse

def get_linkedin_token():
    """Interactive script to get LinkedIn access token"""
    
    print("=" * 60)
    print("LinkedIn Access Token Generator")
    print("=" * 60)
    print()
    
    # Get credentials from user
    print("First, get your credentials from LinkedIn Developers:")
    print("https://www.linkedin.com/developers/apps")
    print()
    
    client_id = input("77d9onsf2jz7x9").strip()
    client_secret = input("WPL_AP1.PoHrcrR0q2lVwjb4.NpKjRg==").strip()
    
    redirect_uri = 'https://localhost:8080/callback'
    
    print()
    print("-" * 60)
    print("STEP 1: Authorization")
    print("-" * 60)
    print()
    
    # Build authorization URL
    auth_params = {
        'response_type': 'code',
        'client_id': client_id,
        'redirect_uri': redirect_uri,
        'scope': 'openid profile email w_member_social'
    }
    
    auth_url = f"https://www.linkedin.com/oauth/v2/authorization?{urlencode(auth_params)}"
    
    print("1. Visit this URL in your browser:")
    print()
    print(auth_url)
    print()
    print("2. Click 'Allow' to authorize the app")
    print("3. You'll be redirected to a URL that starts with: https://localhost:8080/callback?code=...")
    print("4. Copy the ENTIRE redirect URL (even though it won't load)")
    print()
    
    redirect_response = input("Paste the full redirect URL here: ").strip()
    
    # Extract code from URL
    try:
        parsed_url = urlparse(redirect_response)
        params = parse_qs(parsed_url.query)
        code = params['code'][0]
        print()
        print(f"✓ Authorization code extracted: {code[:20]}...")
    except Exception as e:
        print()
        print(f"❌ Error parsing URL: {e}")
        print("Make sure you copied the complete URL including 'code=' parameter")
        return
    
    print()
    print("-" * 60)
    print("STEP 2: Exchanging Code for Access Token")
    print("-" * 60)
    print()
    
    # Exchange code for token
    token_params = {
        'grant_type': 'authorization_code',
        'code': code,
        'redirect_uri': redirect_uri,
        'client_id': client_id,
        'client_secret': client_secret
    }
    
    try:
        response = requests.post(
            'https://www.linkedin.com/oauth/v2/accessToken',
            data=token_params
        )
        response.raise_for_status()
        token_data = response.json()
        
        print("✅ SUCCESS! Token generated")
        print()
        print("=" * 60)
        print("YOUR ACCESS TOKEN:")
        print("=" * 60)
        print()
        print(token_data['access_token'])
        print()
        print("=" * 60)
        print()
        print(f"⏰ This token expires in: {token_data['expires_in']} seconds")
        print(f"   (approximately {token_data['expires_in'] // 86400} days)")
        print()
        print("📋 NEXT STEPS:")
        print("1. Copy the token above")
        print("2. Go to your GitHub repository settings")
        print("3. Go to Secrets → Actions")
        print("4. Add/Update the secret: LINKEDIN_ACCESS_TOKEN")
        print("5. Paste this token as the value")
        print()
        print("⚠️  SECURITY NOTE:")
        print("   - Keep this token SECRET")
        print("   - Never commit it to Git")
        print("   - Set a reminder to refresh it before it expires")
        print()
        
        # Save to file (optional)
        save = input("Save token to file? (y/n): ").strip().lower()
        if save == 'y':
            with open('linkedin_token.txt', 'w') as f:
                f.write(f"Access Token: {token_data['access_token']}\n")
                f.write(f"Expires in: {token_data['expires_in']} seconds\n")
                f.write(f"Generated: {requests.utils.default_headers()}\n")
            print("✓ Token saved to: linkedin_token.txt")
            print("⚠️  Remember to add this file to .gitignore!")
        
    except requests.exceptions.HTTPError as e:
        print(f"❌ Error getting token: {e}")
        print(f"Response: {e.response.text}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")


def refresh_token():
    """Refresh an existing token (if you have a refresh token)"""
    print("=" * 60)
    print("Token Refresh (For future use)")
    print("=" * 60)
    print()
    print("Note: LinkedIn's OAuth 2.0 tokens expire after 60 days.")
    print("You'll need to run this script again to get a new token.")
    print()
    print("LinkedIn doesn't provide refresh tokens for the standard OAuth flow,")
    print("so you'll need to re-authorize the app periodically.")
    print()


if __name__ == '__main__':
    print()
    get_linkedin_token()
    print()
