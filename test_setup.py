#!/usr/bin/env python3
"""
LinkedIn Automation - Local Test Script
Run this locally to test your setup before deploying to GitHub Actions
"""

import os
import json
from datetime import datetime

def test_environment_variables():
    """Test if all required environment variables are set"""
    print("\n" + "=" * 60)
    print("Testing Environment Variables")
    print("=" * 60)
    
    required_vars = {
        'LINKEDIN_ACCESS_TOKEN': 'LinkedIn API access token',
        'GOOGLE_CREDENTIALS_JSON': 'Google Service Account credentials',
        'GOOGLE_SHEET_URL': 'Google Sheet URL'
    }
    
    all_set = True
    for var, description in required_vars.items():
        value = os.getenv(var)
        if value:
            print(f"✓ {var}: Set ({len(value)} characters)")
        else:
            print(f"✗ {var}: NOT SET - {description}")
            all_set = False
    
    return all_set


def test_google_credentials():
    """Test Google credentials JSON format"""
    print("\n" + "=" * 60)
    print("Testing Google Credentials")
    print("=" * 60)
    
    try:
        creds_json = os.getenv('GOOGLE_CREDENTIALS_JSON')
        if not creds_json:
            print("✗ No credentials found")
            return False
        
        creds = json.loads(creds_json)
        
        required_fields = ['type', 'project_id', 'private_key', 'client_email']
        for field in required_fields:
            if field in creds:
                if field == 'private_key':
                    print(f"✓ {field}: Present")
                elif field == 'client_email':
                    print(f"✓ {field}: {creds[field]}")
                else:
                    print(f"✓ {field}: {creds[field]}")
            else:
                print(f"✗ {field}: Missing")
                return False
        
        print("\n💡 TIP: Share your Google Sheet with this email:")
        print(f"   {creds['client_email']}")
        
        return True
        
    except json.JSONDecodeError as e:
        print(f"✗ Invalid JSON format: {e}")
        return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def test_google_sheets_connection():
    """Test connection to Google Sheets"""
    print("\n" + "=" * 60)
    print("Testing Google Sheets Connection")
    print("=" * 60)
    
    try:
        import gspread
        from google.oauth2.service_account import Credentials
        
        creds_json = os.getenv('GOOGLE_CREDENTIALS_JSON')
        sheet_url = os.getenv('GOOGLE_SHEET_URL')
        
        if not creds_json or not sheet_url:
            print("✗ Missing credentials or sheet URL")
            return False
        
        # Setup credentials
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds_dict = json.loads(creds_json)
        credentials = Credentials.from_service_account_info(creds_dict, scopes=scopes)
        
        gc = gspread.authorize(credentials)
        sheet = gc.open_by_url(sheet_url).sheet1
        
        # Test reading
        headers = sheet.row_values(1)
        print(f"✓ Connected to Google Sheet")
        print(f"✓ Found {len(headers)} columns: {', '.join(headers)}")
        
        # Check expected columns
        expected = ['Date', 'Time', 'Content', 'Profile Type']
        missing = [col for col in expected if col not in headers]
        if missing:
            print(f"⚠️  Missing expected columns: {', '.join(missing)}")
        else:
            print(f"✓ All expected columns present")
        
        # Count rows
        all_values = sheet.get_all_values()
        print(f"✓ Sheet has {len(all_values) - 1} content rows (excluding header)")
        
        return True
        
    except Exception as e:
        print(f"✗ Error connecting to Google Sheets: {e}")
        print("\nMake sure:")
        print("1. You've shared the sheet with the service account email")
        print("2. The service account has 'Editor' permissions")
        print("3. The sheet URL is correct")
        return False


def test_linkedin_token():
    """Test LinkedIn API token"""
    print("\n" + "=" * 60)
    print("Testing LinkedIn Access Token")
    print("=" * 60)
    
    try:
        import requests
        
        token = os.getenv('LINKEDIN_ACCESS_TOKEN')
        if not token:
            print("✗ No access token found")
            return False
        
        headers = {
            'Authorization': f'Bearer {token}',
            'Content-Type': 'application/json'
        }
        
        # Test token by getting user info
        response = requests.get('https://api.linkedin.com/v2/userinfo', headers=headers)
        
        if response.status_code == 200:
            user_info = response.json()
            print(f"✓ Token is valid")
            print(f"✓ Authenticated as: {user_info.get('name', 'Unknown')}")
            print(f"✓ Email: {user_info.get('email', 'N/A')}")
            return True
        elif response.status_code == 401:
            print(f"✗ Token is invalid or expired")
            print(f"   Response: {response.text}")
            return False
        else:
            print(f"⚠️  Unexpected response: {response.status_code}")
            print(f"   {response.text}")
            return False
            
    except Exception as e:
        print(f"✗ Error testing token: {e}")
        return False


def test_full_workflow():
    """Test the complete workflow with a dry run"""
    print("\n" + "=" * 60)
    print("Testing Complete Workflow (Dry Run)")
    print("=" * 60)
    
    try:
        import gspread
        from google.oauth2.service_account import Credentials
        from datetime import datetime, timedelta
        
        # Connect to sheet
        creds_json = os.getenv('GOOGLE_CREDENTIALS_JSON')
        sheet_url = os.getenv('GOOGLE_SHEET_URL')
        
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds_dict = json.loads(creds_json)
        credentials = Credentials.from_service_account_info(creds_dict, scopes=scopes)
        
        gc = gspread.authorize(credentials)
        sheet = gc.open_by_url(sheet_url).sheet1
        
        # Get all records
        records = sheet.get_all_records()
        
        now = datetime.now()
        scheduled_count = 0
        
        print(f"\nAnalyzing {len(records)} rows...")
        print(f"Current time: {now.strftime('%Y-%m-%d %H:%M')}")
        print()
        
        for idx, record in enumerate(records, start=2):
            try:
                # Skip posted
                if str(record.get('Status', '')).lower() == 'posted':
                    continue
                
                # Parse date/time
                scheduled_date = datetime.strptime(record['Date'], '%Y-%m-%d')
                scheduled_time = datetime.strptime(record['Time'], '%H:%M').time()
                scheduled_datetime = datetime.combine(scheduled_date.date(), scheduled_time)
                
                # Check if would be posted
                time_diff = abs((now - scheduled_datetime).total_seconds())
                
                if time_diff <= 900:  # 15 minutes
                    scheduled_count += 1
                    print(f"✓ Row {idx} would be posted:")
                    print(f"   Time: {scheduled_datetime.strftime('%Y-%m-%d %H:%M')}")
                    print(f"   Type: {record.get('Profile Type', 'personal')}")
                    print(f"   Content preview: {record['Content'][:50]}...")
                    print()
                
            except Exception as e:
                print(f"⚠️  Row {idx} has an error: {e}")
        
        if scheduled_count == 0:
            print("ℹ️  No posts scheduled for current time window (±15 minutes)")
            print("\nTo test posting, add a row with:")
            print(f"   Date: {now.strftime('%Y-%m-%d')}")
            print(f"   Time: {now.strftime('%H:%M')}")
            print(f"   Content: This is a test post")
            print(f"   Profile Type: personal")
        else:
            print(f"✓ Found {scheduled_count} post(s) that would be posted now")
            print("\n⚠️  This was a DRY RUN - no posts were actually made")
            print("   To post for real, run: python linkedin_automation.py")
        
        return True
        
    except Exception as e:
        print(f"✗ Error in workflow test: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "🚀" * 30)
    print("LinkedIn Automation - Test Suite")
    print("🚀" * 30)
    
    tests = [
        ("Environment Variables", test_environment_variables),
        ("Google Credentials Format", test_google_credentials),
        ("Google Sheets Connection", test_google_sheets_connection),
        ("LinkedIn API Token", test_linkedin_token),
        ("Full Workflow", test_full_workflow),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Test crashed: {e}")
            results.append((name, False))
    
    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
    
    all_passed = all(r[1] for r in results)
    
    print()
    if all_passed:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Commit and push your code to GitHub")
        print("2. Add secrets to GitHub repository settings")
        print("3. Trigger the workflow manually or wait for scheduled run")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("- Make sure all environment variables are set")
        print("- Share Google Sheet with service account email")
        print("- Regenerate LinkedIn token if expired")
    
    return all_passed


if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)
