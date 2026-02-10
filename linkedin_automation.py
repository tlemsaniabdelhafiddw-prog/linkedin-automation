#!/usr/bin/env python3
"""
LinkedIn Post Automation
Automatically posts content from Google Sheets to LinkedIn (personal & company profiles)
"""

import os
import json
import requests
from datetime import datetime, timedelta
from typing import List, Dict, Optional
import gspread
from google.oauth2.service_account import Credentials
from time import sleep

class LinkedInPoster:
    """Handles posting to LinkedIn personal and company profiles"""
    
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json',
            'X-Restli-Protocol-Version': '2.0.0'
        }
        self.base_url = 'https://api.linkedin.com/v2'
    
    def get_user_info(self) -> Dict:
        """Get authenticated user's profile information"""
        url = f'{self.base_url}/userinfo'
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        return response.json()
    
    def post_to_personal(self, text: str, image_url: Optional[str] = None) -> Dict:
        """Post to personal LinkedIn profile"""
        try:
            # Get user URN
            user_info = self.get_user_info()
            author_urn = f"urn:li:person:{user_info['sub']}"
            
            # Build post payload
            post_data = {
                "author": author_urn,
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": text
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            # Add image if provided
            if image_url:
                post_data["specificContent"]["com.linkedin.ugc.ShareContent"]["shareMediaCategory"] = "IMAGE"
                post_data["specificContent"]["com.linkedin.ugc.ShareContent"]["media"] = [{
                    "status": "READY",
                    "description": {
                        "text": "Post image"
                    },
                    "media": image_url,
                    "title": {
                        "text": "Image"
                    }
                }]
            
            # Post to LinkedIn
            url = f'{self.base_url}/ugcPosts'
            response = requests.post(url, headers=self.headers, json=post_data)
            response.raise_for_status()
            
            return {
                'success': True,
                'response': response.json(),
                'type': 'personal'
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'type': 'personal'
            }
    
    def post_to_company(self, company_id: str, text: str, image_url: Optional[str] = None) -> Dict:
        """Post to company LinkedIn page"""
        try:
            author_urn = f"urn:li:organization:{company_id}"
            
            # Build post payload
            post_data = {
                "author": author_urn,
                "lifecycleState": "PUBLISHED",
                "specificContent": {
                    "com.linkedin.ugc.ShareContent": {
                        "shareCommentary": {
                            "text": text
                        },
                        "shareMediaCategory": "NONE"
                    }
                },
                "visibility": {
                    "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
                }
            }
            
            # Add image if provided
            if image_url:
                post_data["specificContent"]["com.linkedin.ugc.ShareContent"]["shareMediaCategory"] = "IMAGE"
                post_data["specificContent"]["com.linkedin.ugc.ShareContent"]["media"] = [{
                    "status": "READY",
                    "description": {
                        "text": "Post image"
                    },
                    "media": image_url,
                    "title": {
                        "text": "Image"
                    }
                }]
            
            # Post to LinkedIn
            url = f'{self.base_url}/ugcPosts'
            response = requests.post(url, headers=self.headers, json=post_data)
            response.raise_for_status()
            
            return {
                'success': True,
                'response': response.json(),
                'type': 'company'
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'type': 'company'
            }


class ContentCalendar:
    """Manages content calendar from Google Sheets"""
    
    def __init__(self, credentials_json: str, sheet_url: str):
        """Initialize Google Sheets connection"""
        # Setup credentials
        scopes = [
            'https://www.googleapis.com/auth/spreadsheets',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds_dict = json.loads(credentials_json)
        credentials = Credentials.from_service_account_info(creds_dict, scopes=scopes)
        
        self.gc = gspread.authorize(credentials)
        self.sheet = self.gc.open_by_url(sheet_url).sheet1
    
    def get_scheduled_posts(self) -> List[Dict]:
        """Get posts scheduled for current time"""
        all_records = self.sheet.get_all_records()
        now = datetime.now()
        scheduled_posts = []
        
        for idx, record in enumerate(all_records, start=2):  # Start at 2 (header is row 1)
            # Skip if already posted
            if str(record.get('Status', '')).lower() == 'posted':
                continue
            
            # Parse scheduled date and time
            try:
                scheduled_date = datetime.strptime(record['Date'], '%Y-%m-%d')
                scheduled_time = datetime.strptime(record['Time'], '%H:%M').time()
                scheduled_datetime = datetime.combine(scheduled_date.date(), scheduled_time)
                
                # Check if it's time to post (within 15 minute window)
                time_diff = abs((now - scheduled_datetime).total_seconds())
                if time_diff <= 900:  # 15 minutes
                    scheduled_posts.append({
                        'row': idx,
                        'content': record['Content'],
                        'profile_type': record.get('Profile Type', 'personal').lower(),
                        'company_id': record.get('Company ID', ''),
                        'image_url': record.get('Image URL', ''),
                        'scheduled_time': scheduled_datetime
                    })
            except (ValueError, KeyError) as e:
                print(f"Error parsing row {idx}: {e}")
                continue
        
        return scheduled_posts
    
    def mark_as_posted(self, row: int, result: Dict):
        """Mark a post as posted in the sheet"""
        status = 'Posted ✓' if result['success'] else f"Failed: {result.get('error', 'Unknown')}"
        self.sheet.update_cell(row, 5, status)  # Column 5 is Status
        posted_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.sheet.update_cell(row, 6, posted_time)  # Column 6 is Posted Time


def main():
    """Main automation logic"""
    print(f"🚀 LinkedIn Automation Started - {datetime.now()}")
    
    # Load configuration from environment variables
    linkedin_token = os.getenv('LINKEDIN_ACCESS_TOKEN')
    google_creds = os.getenv('GOOGLE_CREDENTIALS_JSON')
    sheet_url = os.getenv('GOOGLE_SHEET_URL')
    
    if not all([linkedin_token, google_creds, sheet_url]):
        print("❌ Missing required environment variables!")
        print("Required: LINKEDIN_ACCESS_TOKEN, GOOGLE_CREDENTIALS_JSON, GOOGLE_SHEET_URL")
        return
    
    try:
        # Initialize services
        poster = LinkedInPoster(linkedin_token)
        calendar = ContentCalendar(google_creds, sheet_url)
        
        # Get scheduled posts
        posts = calendar.get_scheduled_posts()
        print(f"📋 Found {len(posts)} post(s) scheduled for now")
        
        # Process each post
        for post in posts:
            print(f"\n📝 Processing post (Row {post['row']})")
            print(f"   Type: {post['profile_type']}")
            print(f"   Content: {post['content'][:50]}...")
            
            # Post based on profile type
            if post['profile_type'] == 'company':
                if not post['company_id']:
                    result = {
                        'success': False,
                        'error': 'Company ID required for company posts'
                    }
                else:
                    result = poster.post_to_company(
                        post['company_id'],
                        post['content'],
                        post['image_url'] if post['image_url'] else None
                    )
            else:  # personal
                result = poster.post_to_personal(
                    post['content'],
                    post['image_url'] if post['image_url'] else None
                )
            
            # Update status in sheet
            calendar.mark_as_posted(post['row'], result)
            
            if result['success']:
                print(f"   ✅ Posted successfully to {post['profile_type']} profile")
            else:
                print(f"   ❌ Failed: {result.get('error', 'Unknown error')}")
            
            # Rate limiting - wait between posts
            sleep(2)
        
        print(f"\n✨ Automation completed - {datetime.now()}")
        
    except Exception as e:
        print(f"❌ Error in automation: {str(e)}")
        raise


if __name__ == '__main__':
    main()
