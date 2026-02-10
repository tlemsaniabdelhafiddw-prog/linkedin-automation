# LinkedIn Post Automation - Complete Setup Guide

This guide will walk you through setting up free, automated LinkedIn posting for both personal and company profiles.

## 📋 Overview

**What you'll build:**
- Automated posting to LinkedIn personal & company profiles
- Content calendar in Google Sheets
- Free cloud automation via GitHub Actions
- Runs every hour, posts content scheduled for that time

**Cost:** 100% Free using free tiers

---

## 🚀 Setup Steps

### Step 1: Create Google Sheets Content Calendar

1. **Create a new Google Sheet** with these exact column headers (Row 1):
   ```
   Date | Time | Content | Profile Type | Status | Posted Time | Image URL | Company ID
   ```

2. **Column Descriptions:**
   - **Date**: Format `YYYY-MM-DD` (e.g., `2026-02-15`)
   - **Time**: Format `HH:MM` in 24-hour (e.g., `14:30`)
   - **Content**: Your post text (up to 3000 characters)
   - **Profile Type**: Either `personal` or `company`
   - **Status**: Leave empty (auto-filled by script)
   - **Posted Time**: Leave empty (auto-filled by script)
   - **Image URL**: (Optional) Direct URL to image
   - **Company ID**: Required only for company posts (see Step 3)

3. **Example rows:**
   ```
   2026-02-10 | 09:00 | Excited to share my latest project! | personal | | | |
   2026-02-10 | 14:00 | New product launch! 🚀 | company | | | https://example.com/image.jpg | 12345678
   ```

4. **Get your Sheet URL:**
   - Click "Share" → "Anyone with the link can view"
   - Copy the full URL

---

### Step 2: Set Up Google Service Account

1. **Go to Google Cloud Console:**
   - Visit: https://console.cloud.google.com/
   - Create a new project (e.g., "LinkedIn Automation")

2. **Enable Google Sheets API:**
   - Navigate to "APIs & Services" → "Library"
   - Search for "Google Sheets API"
   - Click "Enable"
   - Repeat for "Google Drive API"

3. **Create Service Account:**
   - Go to "APIs & Services" → "Credentials"
   - Click "Create Credentials" → "Service Account"
   - Name it "linkedin-automation"
   - Click "Create and Continue"
   - Skip optional steps, click "Done"

4. **Create Service Account Key:**
   - Click on the service account you just created
   - Go to "Keys" tab
   - Click "Add Key" → "Create New Key"
   - Choose "JSON" format
   - Download the JSON file (keep it safe!)

5. **Share Google Sheet with Service Account:**
   - Open the JSON file you downloaded
   - Find the `client_email` field (looks like: `linkedin-automation@project-id.iam.gserviceaccount.com`)
   - Go to your Google Sheet
   - Click "Share"
   - Paste the service account email
   - Give "Editor" access
   - Uncheck "Notify people"
   - Click "Share"

---

### Step 3: Set Up LinkedIn API Access

#### For Personal Profile:

1. **Create LinkedIn App:**
   - Go to: https://www.linkedin.com/developers/apps
   - Click "Create app"
   - Fill in:
     - App name: "My LinkedIn Automation"
     - LinkedIn Page: Choose any page you admin (create a test page if needed)
     - App logo: Upload any image
     - Legal agreement: Check the box
   - Click "Create app"

2. **Configure Products:**
   - In your app, go to "Products" tab
   - Request access to "Share on LinkedIn"
   - Wait for approval (usually instant for Share on LinkedIn)

3. **Get Credentials:**
   - Go to "Auth" tab
   - Copy "Client ID" and "Client Secret"

4. **Set Redirect URL:**
   - Under "OAuth 2.0 settings"
   - Add redirect URL: `https://localhost:8080/callback`
   - Click "Update"

5. **Generate Access Token:**
   
   Run this Python script locally to get your access token:
   
   ```python
   # get_linkedin_token.py
   import requests
   from urllib.parse import urlencode
   
   CLIENT_ID = 'your_client_id'
   CLIENT_SECRET = 'your_client_secret'
   REDIRECT_URI = 'https://localhost:8080/callback'
   
   # Step 1: Get authorization URL
   auth_params = {
       'response_type': 'code',
       'client_id': CLIENT_ID,
       'redirect_uri': REDIRECT_URI,
       'scope': 'openid profile email w_member_social'
   }
   
   auth_url = f"https://www.linkedin.com/oauth/v2/authorization?{urlencode(auth_params)}"
   print(f"Visit this URL and authorize:\n{auth_url}\n")
   
   # Step 2: After authorizing, paste the code from URL
   code = input("Paste the 'code' from the redirect URL: ")
   
   # Step 3: Exchange code for access token
   token_params = {
       'grant_type': 'authorization_code',
       'code': code,
       'redirect_uri': REDIRECT_URI,
       'client_id': CLIENT_ID,
       'client_secret': CLIENT_SECRET
   }
   
   response = requests.post('https://www.linkedin.com/oauth/v2/accessToken', data=token_params)
   token_data = response.json()
   
   print(f"\n✅ Access Token: {token_data['access_token']}")
   print(f"Expires in: {token_data['expires_in']} seconds")
   ```
   
   - Replace CLIENT_ID and CLIENT_SECRET
   - Run: `python get_linkedin_token.py`
   - Visit the URL shown
   - Click "Allow"
   - Copy the `code` parameter from the redirect URL
   - Paste it into the script
   - **Save the access token** (valid for 60 days)

#### For Company Profile:

1. **Get Company ID:**
   - Go to your company's LinkedIn page
   - Click "View as member"
   - Look at the URL: `linkedin.com/company/YOUR-COMPANY-ID/`
   - Copy the number (e.g., `12345678`)

2. **Ensure App Has Company Access:**
   - In LinkedIn Developers, go to your app
   - Go to "Settings" tab
   - Make sure the LinkedIn Page associated with the app is YOUR company page
   - If not, you'll need to be an admin of that page

3. **Company posts require the same access token** but use the Company ID in your Google Sheet

---

### Step 4: Set Up GitHub Repository

1. **Create GitHub Account** (if you don't have one):
   - Go to: https://github.com/join

2. **Create New Repository:**
   - Click the "+" icon → "New repository"
   - Name: `linkedin-automation`
   - Choose "Public" (for free unlimited Actions)
   - Check "Add a README file"
   - Click "Create repository"

3. **Upload Files:**
   - Click "Add file" → "Upload files"
   - Upload:
     - `linkedin_automation.py`
     - `requirements.txt`
   - Commit changes

4. **Create Workflow Directory:**
   - Click "Add file" → "Create new file"
   - Type: `.github/workflows/linkedin_automation.yml`
   - Paste the workflow YAML content
   - Commit changes

---

### Step 5: Configure GitHub Secrets

1. **Go to Repository Settings:**
   - Click "Settings" tab in your repo
   - Click "Secrets and variables" → "Actions"

2. **Add Three Secrets:**
   
   Click "New repository secret" for each:
   
   **Secret 1: LINKEDIN_ACCESS_TOKEN**
   - Name: `LINKEDIN_ACCESS_TOKEN`
   - Value: Your LinkedIn access token from Step 3
   
   **Secret 2: GOOGLE_CREDENTIALS_JSON**
   - Name: `GOOGLE_CREDENTIALS_JSON`
   - Value: Open your downloaded service account JSON file
   - Copy the ENTIRE contents (all the JSON)
   - Paste it here
   
   **Secret 3: GOOGLE_SHEET_URL**
   - Name: `GOOGLE_SHEET_URL`
   - Value: Your Google Sheet URL from Step 1

---

### Step 6: Test the Automation

1. **Add Test Post to Google Sheet:**
   ```
   Date: [Today's date]
   Time: [Current time + 5 minutes]
   Content: This is a test post from my automation! 🚀
   Profile Type: personal
   ```

2. **Manually Trigger Workflow:**
   - Go to "Actions" tab in GitHub
   - Click "LinkedIn Post Automation"
   - Click "Run workflow" dropdown
   - Click "Run workflow" button

3. **Check Results:**
   - Watch the workflow run (takes ~30 seconds)
   - Check your LinkedIn profile for the post
   - Check Google Sheet - Status column should show "Posted ✓"

---

## 📅 Usage

### Scheduling Posts

Just add rows to your Google Sheet:

**Personal Post:**
```
2026-02-15 | 10:00 | Just finished an amazing project! | personal | | | |
```

**Company Post with Image:**
```
2026-02-15 | 14:00 | New product launch! | company | | | https://example.com/image.jpg | 12345678
```

**Tips:**
- Automation runs every hour
- Posts scheduled within 15 minutes of the current time will be posted
- Use unique times to avoid duplicate posts
- Images must be publicly accessible URLs

---

## 🔧 Customization

### Change Schedule Frequency

Edit `.github/workflows/linkedin_automation.yml`:

```yaml
schedule:
  # Every 30 minutes
  - cron: '*/30 * * * *'
  
  # Every 4 hours
  - cron: '0 */4 * * *'
  
  # Twice a day (9 AM and 5 PM UTC)
  - cron: '0 9,17 * * *'
```

### Adjust Time Window

In `linkedin_automation.py`, change this line:
```python
if time_diff <= 900:  # 15 minutes = 900 seconds
```

To:
```python
if time_diff <= 1800:  # 30 minutes
```

---

## 🔄 Token Refresh

LinkedIn access tokens expire after 60 days. You'll need to:

1. Re-run the `get_linkedin_token.py` script
2. Update the `LINKEDIN_ACCESS_TOKEN` secret in GitHub

**Pro tip:** Set a calendar reminder for 55 days from now!

---

## 🐛 Troubleshooting

### "Failed: 401 Unauthorized"
- Your LinkedIn token expired - regenerate it
- Update the GitHub secret

### "Failed: Company ID required"
- Make sure you added the Company ID in the Google Sheet
- Verify the ID is correct (numbers only)

### "Post not appearing"
- Check the Status column in Google Sheet
- Look at GitHub Actions logs for errors
- Verify scheduled time is within 15-minute window

### "Permission denied" for Google Sheets
- Verify you shared the sheet with the service account email
- Give "Editor" permissions

---

## 🎯 Best Practices

1. **Test first:** Always test with personal posts before company posts
2. **Time zones:** GitHub Actions runs in UTC - adjust your schedule accordingly
3. **Content quality:** Preview your posts in the Google Sheet
4. **Backup:** Keep a copy of your content calendar
5. **Rate limits:** Don't schedule too many posts at once (max 1 per profile every 5 minutes)

---

## 📊 Google Sheet Template

Here's a ready-to-use template you can copy:

| Date | Time | Content | Profile Type | Status | Posted Time | Image URL | Company ID |
|------|------|---------|--------------|--------|-------------|-----------|------------|
| 2026-02-15 | 09:00 | Excited to share my latest blog post about AI! Check it out: [link] | personal | | | | |
| 2026-02-15 | 14:00 | 🚀 Big announcement! We're launching our new product next week. Stay tuned! | company | | | https://example.com/product.jpg | 12345678 |
| 2026-02-16 | 10:30 | Lessons learned from building my first startup | personal | | | | |

---

## 🎉 You're Done!

Your LinkedIn automation is now set up and running! The system will:
- ✅ Check your Google Sheet every hour
- ✅ Post scheduled content automatically
- ✅ Track what's been posted
- ✅ Handle both personal and company profiles

**Next Steps:**
1. Fill out your content calendar for the week
2. Monitor the first few posts to ensure everything works
3. Enjoy your automated LinkedIn presence!

---

## 💡 Advanced Features (Optional)

### Add Hashtags
Just include them in your content:
```
Excited about #AI and #MachineLearning! 🤖
```

### Multi-Image Posts
LinkedIn API v2 supports multiple images, but requires more complex setup. Let me know if you want this feature!

### Analytics Tracking
You can extend the script to track post performance using LinkedIn's Analytics API.

---

## 📞 Support

If you run into issues:
1. Check the GitHub Actions logs
2. Verify all secrets are set correctly
3. Test with a simple personal post first
4. Double-check your Google Sheet format

Happy automating! 🎉
