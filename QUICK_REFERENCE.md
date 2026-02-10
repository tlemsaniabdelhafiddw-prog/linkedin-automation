# LinkedIn Automation - Quick Reference

## 🎯 Content Calendar Format

```
Date (YYYY-MM-DD) | Time (HH:MM) | Content | Profile Type | Status | Posted Time | Image URL | Company ID
```

**Example Personal Post:**
```
2026-02-15 | 09:00 | Excited to share my new project! | personal | | | |
```

**Example Company Post:**
```
2026-02-15 | 14:00 | Product launch! | company | | | https://image.url | 12345678
```

---

## ⚙️ Setup Checklist

- [ ] Create Google Sheet with correct columns
- [ ] Create Google Service Account
- [ ] Download service account JSON
- [ ] Share Google Sheet with service account email
- [ ] Create LinkedIn App
- [ ] Get LinkedIn access token (run `get_linkedin_token.py`)
- [ ] Create GitHub repository
- [ ] Upload code files
- [ ] Add 3 GitHub Secrets:
  - [ ] `LINKEDIN_ACCESS_TOKEN`
  - [ ] `GOOGLE_CREDENTIALS_JSON`
  - [ ] `GOOGLE_SHEET_URL`
- [ ] Test with manual workflow run
- [ ] Set 60-day token refresh reminder

---

## 🔧 Common Commands

**Local Testing:**
```bash
python test_setup.py          # Test your configuration
python get_linkedin_token.py  # Get new access token
python linkedin_automation.py # Run automation manually
```

**Install Dependencies:**
```bash
pip install -r requirements.txt
```

**Set Environment Variables (Linux/Mac):**
```bash
export LINKEDIN_ACCESS_TOKEN="your_token"
export GOOGLE_CREDENTIALS_JSON='{"type":"service_account",...}'
export GOOGLE_SHEET_URL="https://docs.google.com/spreadsheets/d/..."
```

**Set Environment Variables (Windows PowerShell):**
```powershell
$env:LINKEDIN_ACCESS_TOKEN="your_token"
$env:GOOGLE_CREDENTIALS_JSON='{"type":"service_account",...}'
$env:GOOGLE_SHEET_URL="https://docs.google.com/spreadsheets/d/..."
```

---

## 📅 Schedule Configurations

**Every hour:**
```yaml
- cron: '0 * * * *'
```

**Every 30 minutes:**
```yaml
- cron: '*/30 * * * *'
```

**Every 2 hours:**
```yaml
- cron: '0 */2 * * *'
```

**Weekdays at 9 AM and 5 PM (UTC):**
```yaml
- cron: '0 9,17 * * 1-5'
```

**Daily at specific time (e.g., 10:30 AM UTC):**
```yaml
- cron: '30 10 * * *'
```

---

## 🔍 Troubleshooting Quick Fixes

| Problem | Solution |
|---------|----------|
| Token expired | Run `get_linkedin_token.py` → Update GitHub secret |
| Can't access sheet | Share with service account email as Editor |
| Post not appearing | Check time is within 15-min window |
| 401 error | Token invalid - regenerate it |
| Company post failed | Verify Company ID and admin access |

---

## 🎨 Post Content Tips

**Character Limits:**
- Max post length: 3,000 characters
- Recommended: 150-300 characters for best engagement

**Best Practices:**
- Use emojis sparingly (1-3 per post)
- Include hashtags (3-5 relevant ones)
- Add a call-to-action
- Ask questions to boost engagement
- Tag relevant people/companies (in LinkedIn, not the sheet)

**Optimal Posting Times (adjust for your timezone):**
- Tuesday-Thursday: 9-11 AM
- Wednesday: Best overall day
- Avoid: Early mornings, late nights, weekends

---

## 🔐 Security Reminders

✅ **DO:**
- Use GitHub Secrets for all credentials
- Add `.env` to `.gitignore`
- Refresh tokens before they expire
- Keep service account JSON private

❌ **DON'T:**
- Commit tokens/credentials to Git
- Share access tokens publicly
- Use production tokens for testing
- Store credentials in code files

---

## 📊 Google Sheet Columns Explained

1. **Date**: Schedule date (YYYY-MM-DD)
2. **Time**: Schedule time (HH:MM in 24-hour format)
3. **Content**: Your post text (max 3000 chars)
4. **Profile Type**: `personal` or `company`
5. **Status**: Auto-filled (Posted ✓ or error message)
6. **Posted Time**: Auto-filled (when posted)
7. **Image URL**: (Optional) Direct link to public image
8. **Company ID**: Required for company posts only

---

## 🚀 GitHub Actions Quick Reference

**Manual Trigger:**
1. Go to your repo → Actions tab
2. Click "LinkedIn Post Automation"
3. Click "Run workflow"
4. Click green "Run workflow" button

**Check Logs:**
1. Go to Actions tab
2. Click on a workflow run
3. Click on "post-to-linkedin" job
4. Expand steps to see output

**Disable Automation:**
1. Go to Actions tab
2. Click "LinkedIn Post Automation"
3. Click "..." menu → "Disable workflow"

---

## 📞 Getting Help

**Check in this order:**
1. Google Sheet Status column (shows errors)
2. GitHub Actions logs (detailed output)
3. Test locally with `test_setup.py`
4. Re-read SETUP_GUIDE.md
5. Check LinkedIn Developer Console for API issues

---

## ⏰ Token Refresh Schedule

LinkedIn tokens expire every **60 days**.

**Set reminders for:**
- Day 55: Prepare to refresh
- Day 58: Refresh token
- Day 60: Last day before expiration

**Refresh process:**
1. Run `python get_linkedin_token.py`
2. Copy new token
3. Update `LINKEDIN_ACCESS_TOKEN` secret in GitHub
4. Done! (Takes 2 minutes)

---

## 💡 Pro Tips

1. **Batch Create Posts**: Fill out a week's worth of content at once
2. **Time Zone Math**: GitHub Actions uses UTC - calculate your local offset
3. **Test First**: Always test with personal posts before company posts
4. **Backup Calendar**: Keep a backup copy of your Google Sheet
5. **Monitor First Week**: Check daily to ensure everything works smoothly
6. **Use Templates**: Create post templates for common content types
7. **Track Performance**: Note which post types get the most engagement

---

## 📈 Scaling Up

**Want to post more frequently?**
1. Change cron to `*/15 * * * *` (every 15 min)
2. Adjust time window in code if needed

**Managing multiple companies?**
- Use different rows with different Company IDs
- All can be in the same sheet
- Same access token can post to multiple companies (if you're admin)

**Multiple LinkedIn accounts?**
- Create separate repositories for each account
- Each needs its own access token
- Can use the same Google Sheet (different tabs)

---

**Last Updated:** February 2026
**Version:** 1.0
