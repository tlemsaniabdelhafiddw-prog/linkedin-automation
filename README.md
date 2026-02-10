# LinkedIn Post Automation 🚀

Automatically post to LinkedIn personal and company profiles using Google Sheets as your content calendar. **100% free** using GitHub Actions.

## ✨ Features

- 📅 **Content Calendar**: Manage posts in Google Sheets
- 🤖 **Automated Posting**: Runs every hour via GitHub Actions
- 👤 **Personal & Company**: Post to both profile types
- 🖼️ **Image Support**: Include images in your posts
- ✅ **Status Tracking**: Automatically marks posts as posted
- 💰 **Completely Free**: Uses free tiers of GitHub, Google, and LinkedIn

## 🎯 Quick Start

### Prerequisites

- GitHub account
- Google account
- LinkedIn account (personal or company admin access)

### Setup Time: ~30 minutes

Follow the **[Complete Setup Guide](SETUP_GUIDE.md)** for detailed instructions.

### Quick Summary

1. **Create Google Sheet** with content calendar
2. **Set up Google Service Account** for API access
3. **Create LinkedIn App** and get access token
4. **Upload code to GitHub** repository
5. **Add secrets** to GitHub Actions
6. **Done!** Posts will automatically publish on schedule

## 📋 Google Sheet Format

Your content calendar should have these columns:

| Date | Time | Content | Profile Type | Status | Posted Time | Image URL | Company ID |
|------|------|---------|--------------|--------|-------------|-----------|------------|
| 2026-02-15 | 09:00 | My first automated post! | personal | | | | |
| 2026-02-15 | 14:00 | Company announcement 🎉 | company | | | https://... | 12345678 |

## 🛠️ Files Included

- `linkedin_automation.py` - Main automation script
- `get_linkedin_token.py` - Helper to get LinkedIn access token
- `test_setup.py` - Test your setup locally before deploying
- `.github/workflows/linkedin_automation.yml` - GitHub Actions workflow
- `requirements.txt` - Python dependencies
- `SETUP_GUIDE.md` - Detailed setup instructions

## 🧪 Testing Locally

Before deploying to GitHub, test your setup:

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export LINKEDIN_ACCESS_TOKEN="your_token"
export GOOGLE_CREDENTIALS_JSON='{"type":"service_account",...}'
export GOOGLE_SHEET_URL="https://docs.google.com/spreadsheets/d/..."

# Run tests
python test_setup.py

# Run automation manually (for testing)
python linkedin_automation.py
```

## 📅 Scheduling

The automation runs every hour by default. Edit `.github/workflows/linkedin_automation.yml` to change:

```yaml
schedule:
  # Every hour
  - cron: '0 * * * *'
  
  # Every 30 minutes
  - cron: '*/30 * * * *'
  
  # Twice daily at 9 AM and 5 PM UTC
  - cron: '0 9,17 * * *'
```

## 🔒 Security

- Never commit sensitive credentials to Git
- Use GitHub Secrets for all tokens
- LinkedIn tokens expire after 60 days - set a reminder to refresh
- Service account JSON should never be in your repository

## 🐛 Troubleshooting

### Token Expired
Re-run `get_linkedin_token.py` and update GitHub secret

### Permission Denied (Google Sheets)
Share your sheet with the service account email as Editor

### Post Not Appearing
- Check GitHub Actions logs
- Verify scheduled time is within 15-minute window
- Confirm Status column in Google Sheet

### Company Posts Failing
- Verify Company ID is correct
- Ensure you're admin of the company page
- Check LinkedIn app is associated with that company

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for more troubleshooting tips.

## 📈 Usage Tips

1. **Plan ahead**: Schedule posts for the entire week
2. **Time zones**: GitHub Actions runs in UTC
3. **Rate limits**: Space posts at least 5 minutes apart
4. **Preview**: Double-check content in Google Sheet before scheduled time
5. **Analytics**: Track which posts perform best

## 🔄 Token Refresh Reminder

LinkedIn access tokens expire after 60 days. Set a calendar reminder to:

1. Run `get_linkedin_token.py` again
2. Update `LINKEDIN_ACCESS_TOKEN` in GitHub Secrets
3. Mark your calendar for another 60 days

## 🎓 How It Works

1. **GitHub Actions** triggers every hour (free, runs in cloud)
2. **Script reads** your Google Sheet for posts scheduled now (±15 min)
3. **Posts to LinkedIn** via official API
4. **Updates sheet** with "Posted ✓" status
5. **Logs everything** in GitHub Actions for debugging

## 🚀 Advanced Features

Want to add more features? Here are some ideas:

- **Multi-image posts**: Upload and share multiple images
- **Analytics**: Track post performance
- **A/B testing**: Test different post versions
- **Smart scheduling**: Auto-optimize posting times
- **Content generation**: AI-powered post suggestions

Open an issue if you'd like these features!

## 📄 License

MIT License - feel free to use and modify!

## 🙋 Support

- **Issues**: Open a GitHub issue
- **Questions**: Check [SETUP_GUIDE.md](SETUP_GUIDE.md)
- **LinkedIn API**: [Official docs](https://learn.microsoft.com/en-us/linkedin/)

## 🌟 Credits

Built with:
- [LinkedIn API](https://www.linkedin.com/developers/)
- [Google Sheets API](https://developers.google.com/sheets)
- [GitHub Actions](https://github.com/features/actions)

---

**Happy Automating!** 🎉

If this helped you, consider starring ⭐ the repo!
