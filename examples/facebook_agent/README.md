# 🚀 Facebook Page Automation Agent

**Free • Open Source • AI-Powered • Runs on Hugging Face Spaces**

Automatically generate and post creative AI art of UAE landmarks to your Facebook page. Built with Python, Gradio, and Hugging Face models. Deploy in seconds. Zero cost.

![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Status](https://img.shields.io/badge/status-production%20ready-brightgreen)
![Free](https://img.shields.io/badge/cost-%240%2Fmonth-brightgreen)

---

## ✨ Features

### 🤖 Intelligent Content Generation
- **4 Content Strategies**: Luxury, Tech, Cultural, Nature
- **AI Image Generation**: Uses free Hugging Face Stable Diffusion models
- **Dynamic Captions**: Contextual, engaging, emoji-rich
- **Random Selection**: Different content every time

### 📱 Facebook Integration
- **Direct Posting**: Post directly to your Facebook page
- **Analytics Tracking**: Log all posts and performance
- **Error Handling**: Automatic error logging and recovery
- **Token Management**: Secure credential handling

### 🎯 User Interface
- **Web-Based Gradio UI**: No installation needed
- **Visual Workflow**: Step-by-step interface
- **Real-Time Preview**: See image before posting
- **Analytics Dashboard**: Track all metrics

### 🌍 Easy Deployment
- **One-Click Deploy**: To Hugging Face Spaces
- **No Server Setup**: Hosted automatically
- **Free Forever**: Zero infrastructure costs
- **Open Source**: MIT licensed, fully customizable

---

## 🚀 Quick Start (2 Minutes)

### Deploy to Hugging Face Spaces

1. **Create Hugging Face Account**
```
https://huggingface.co/join (free)
```

2. **Create New Space**
```
https://huggingface.co/spaces
→ Click "Create New Space"
→ Name: facebook-automation-agent
→ SDK: Gradio
→ License: openrail
→ Click Create
```

3. **Upload Files**
```
Repository → Files
→ Upload: app.py
→ Upload: requirements.txt
```

4. **Done!** 🎉
```
Space auto-builds and deploys (~2-5 min)
Visit: https://huggingface.co/spaces/YOUR_USERNAME/facebook-automation-agent
```

### Get Facebook Credentials

**Page ID**: `facebook.com/pg/YOUR_PAGE_NAME` → number after `/pg/`

**Access Token**:
```
1. developers.facebook.com → Apps → Create App
2. Settings → Basic (copy App ID and Secret)
3. Products → Add Facebook Login
4. Tools → Access Token Tool → Select your page
5. Exchange for long-lived token (60 days):
curl -X GET "https://graph.facebook.com/oauth/access_token?
grant_type=fb_exchange_token
&client_id=YOUR_APP_ID
&client_secret=YOUR_APP_SECRET
&fb_exchange_token=SHORT_TOKEN"
```

### Use the App

1. **Connect**: Enter Page ID + Access Token → Click "Connect"
2. **Generate**: Choose strategy → Click "Generate Post"
3. **Review**: Check image and caption preview
4. **Post**: Click "Post to Facebook"
5. **Track**: View analytics anytime

---

## 📋 Requirements

### For Running Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Required Python 3.8+
python --version

# Run
python app.py
```

### For Deployment
- **Hugging Face Account** (free)
- **Facebook Business Account** (free)
- **Facebook Page** (free)
- **Internet connection** (for APIs)

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│ Gradio Web Interface (UI) │
├─────────────────────────────────────────┤
│ Content Engine │ Image Generator │
│ (Prompt & Caption) │ (Stable Diffusion)│
├─────────────────────────────────────────┤
│ Facebook API │ Analytics Logger │
│ (Graph API v21) │ (JSON Storage) │
└─────────────────────────────────────────┘
```

### Components

**ContentEngine**
- Manages 4 pre-built strategies (Luxury, Tech, Cultural, Nature)
- Generates creative prompts from landmarks + themes
- Creates engaging, emoji-rich captions
- Fully customizable via code

**FreeImageGenerator**
- Uses Hugging Face inference API (free)
- Leverages Stable Diffusion models
- No API key required (slower but free)
- Optional HF token for faster generation
- ~10-60 seconds per image

**FacebookAutomation**
- Posts to Facebook Graph API v21
- Verifies credentials before posting
- Handles image upload and caption attachment
- Returns post ID for tracking

**AnalyticsLogger**
- Logs all successful posts to `analytics.json`
- Tracks landmarks, strategies, timestamps
- Logs errors with context
- Provides summary statistics

**GradioApp**
- Web UI with 3-step workflow
- Real-time credential verification
- Live image preview
- Analytics dashboard

---

## 📊 File Structure

```
facebook-automation-agent/
├── app.py # Main Gradio application
├── requirements.txt # Python dependencies
├── HUGGINGFACE_DEPLOYMENT.md # HF Spaces guide
├── README.md # This file
├── LICENSE # MIT license
├── analytics.json # Auto-created logs
└── .env # Optional local config
```

---

## 🔧 Configuration

### Environment Variables (Optional)

Create `.env` file:
```bash
HF_TOKEN=your_huggingface_token_here
FACEBOOK_PAGE_ID=your_page_id
FACEBOOK_ACCESS_TOKEN=your_access_token
```

**Benefits**:
- Skip entering credentials in UI
- Faster image generation (if HF_TOKEN provided)
- Automated local testing

### Customize Content

Edit `app.py` → `ContentEngine.__init__`:

```python
'your_theme': ContentStrategy(
name='your_theme',
landmarks=['Landmark 1', 'Landmark 2'],
themes=['theme 1', 'theme 2'],
hashtags='#YourHashtags'
)
```

### Switch Image Models

Edit `FreeImageGenerator.FREE_MODELS`:

```python
FREE_MODELS = [
"runwayml/stable-diffusion-v1-5", # Default (fast)
"stabilityai/stable-diffusion-2-1", # Higher quality
"hakurei/waifu-diffusion", # Anime style
]
```

---

## 🚀 Usage Examples

### Example 1: Basic Usage (UI)
```
1. Open Space URL
2. Enter credentials
3. Click Generate
4. Click Post
5. Done!
```

### Example 2: Local Development
```bash
# Clone/download repo
git clone https://github.com/YOUR_USERNAME/facebook-automation-agent
cd facebook-automation-agent

# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py

# Open: http://localhost:7860
```

### Example 3: Batch Generate
```bash
# Generate multiple posts
for i in {1..5}; do
python -c "from app import *; app = GradioApp(); app.generate_post('tech')"
sleep 10
done
```

---

## 📈 Performance & Limits

### Processing Times
| Task | Time |
|------|------|
| Generate image | 10-60 sec (first time slower) |
| Post to Facebook | 2-5 sec |
| Total per post | 15-65 sec |

### Service Limits
| Service | Limit | Notes |
|---------|-------|-------|
| HF Image Gen | 1000/day free | Sufficient for 200 posts |
| Facebook API | 600 calls/10min | Safe for 5 posts/day |
| HF Spaces RAM | 2GB | Plenty for this use case |
| HF Spaces Storage | 5GB | Track years of analytics |

### Optimization Tips
- Add `HF_TOKEN` for 10x faster image generation
- Reuse recent images to reduce API calls
- Cache generated prompts
- Batch process multiple posts

---

## 🔐 Security

### Credential Management
```
❌ DON'T:
- Hardcode tokens in code
- Share tokens in screenshots
- Commit tokens to git
- Paste in public spaces

✅ DO:
- Use HF Spaces Secrets for production
- Use .env files for local development
- Rotate tokens monthly
- Use long-lived tokens (60 days)
```

### HF Spaces Secrets
```
Space Settings → Repository Secrets
Add: HF_TOKEN = your_token
Add: FACEBOOK_TOKEN = your_token (optional)

Tokens are:
- Encrypted at rest
- Only accessible in runtime
- Never logged or exposed
```

---

## 🐛 Troubleshooting

### "Model Loading" Error
**Solution**: Free API auto-loads models (slow first time). Wait 1-2 minutes, then try again. Add `HF_TOKEN` for instant loading.

### "Invalid Token" Error
**Solution**:
- Verify page ID format (numbers only)
- Check token hasn't expired (>60 days old)
- Regenerate at: developers.facebook.com/tools/access-token-tool
- Test: `curl "https://graph.facebook.com/me?access_token=YOUR_TOKEN"`

### Image Upload Failed
**Solution**:
- Verify image was generated (check preview)
- Try simpler caption (no special characters)
- Check page allows photo uploads
- Verify you're page admin

### Slow Performance
**Solution**:
- Add `HF_TOKEN` environment variable (10x faster)
- Use higher-end model: `stabilityai/stable-diffusion-2-1`
- Cache images locally
- Batch generate

---

## 🤝 Contributing

We welcome contributions!

```bash
# Fork on GitHub
# Make changes
# Test locally: python app.py
# Submit pull request

# Areas for contribution:
- New content strategies
- Additional image models
- UI improvements
- Better error handling
- Documentation
- Bug fixes
```

### Development Setup
```bash
git clone https://github.com/YOUR_FORK/facebook-automation-agent
cd facebook-automation-agent
pip install -r requirements.txt
python app.py
```

---

## 📚 Documentation

- **[Hugging Face Deployment](./HUGGINGFACE_DEPLOYMENT.md)** - Complete HF Spaces guide
- **[Code Documentation](./app.py)** - Inline code comments
- **[License](./LICENSE)** - MIT License terms
- **[Facebook Graph API](https://developers.facebook.com/docs/graph-api)** - Official docs

---

## 🎓 Learning Resources

- **Gradio**: https://www.gradio.app/docs
- **Hugging Face**: https://huggingface.co/docs
- **Stable Diffusion**: https://huggingface.co/models?pipeline_tag=text-to-image
- **Facebook Graph API**: https://developers.facebook.com/docs/graph-api
- **Python Requests**: https://requests.readthedocs.io

---

## 📊 Analytics

### What Gets Tracked
- ✅ Post timestamp
- ✅ Landmark used
- ✅ Content strategy
- ✅ Image generated
- ✅ Caption length
- ✅ Post ID (for future metrics)
- ✅ Success/error status

### View Analytics
```
In UI: Click "Refresh Analytics" → See summary

Raw data: Download `analytics.json` from Space Files
```

---

## 🎯 Roadmap

**Completed** ✅
- [x] Gradio web interface
- [x] Free image generation
- [x] Facebook posting
- [x] Analytics logging
- [x] HF Spaces deployment
- [x] Error handling

**Coming Soon** 🚧
- [ ] Instagram support
- [ ] LinkedIn integration
- [ ] Scheduled automation
- [ ] Multi-language support
- [ ] Advanced analytics dashboard
- [ ] Community content library

---

## 💬 Community

- **Issues & Bugs**: [GitHub Issues](https://github.com/YOUR_USERNAME/facebook-automation-agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/YOUR_USERNAME/facebook-automation-agent/discussions)
- **Email**: contact@example.com

---

## 📄 License

MIT License - Use freely for personal or commercial projects

```
Copyright (c) 2025 Facebook Automation Agent Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions...
[See LICENSE file for full terms]
```

---

## 🙏 Credits

Built with:
- [Gradio](https://www.gradio.app) - UI framework
- [Hugging Face](https://huggingface.co) - ML models & hosting
- [Stable Diffusion](https://huggingface.co/spaces/stabilityai/stable-diffusion) - Image generation
- [Facebook Graph API](https://developers.facebook.com) - Social posting
- [Python](https://www.python.org) - Programming language

---

## 📈 Stats

- **Lines of Code**: ~400
- **Dependencies**: 5
- **Free Tier Cost**: $0
- **Setup Time**: 2 minutes
- **Processing Time**: 15-65 seconds per post

---

## ⭐ Show Your Support

If you find this useful:

```bash
# Star on GitHub ⭐
# Fork and customize 🍴
# Share with friends 📢
# Contribute improvements 🤝
# Give feedback 💬
```

---

## 🚀 Get Started Now

**[Deploy to Hugging Face Spaces](./HUGGINGFACE_DEPLOYMENT.md)** →

or

**[Run Locally](#-requirements)** →

---

## FAQ

**Q: Is it really free?**
A: Yes! All components use free tiers. Zero cost to deploy and run.

**Q: Can I modify it?**
A: Yes! MIT license allows full customization for any use case.

**Q: Will my credentials be exposed?**
A: No! Use HF Spaces Secrets for production. Credentials never logged.

**Q: Can I run it locally?**
A: Yes! Just `pip install -r requirements.txt && python app.py`

**Q: How often can I post?**
A: Up to 5-10 times daily recommended. Facebook's rate limit allows much more.

**Q: Does it support Instagram/LinkedIn?**
A: Currently Facebook only. Instagram/LinkedIn support coming soon!

**Q: What if something breaks?**
A: Check logs in Space Settings. Email or open GitHub issue for help.

---

**Made with ❤️ for the community**

*Free • Open Source • AI-Powered • Production Ready*

---

## 🔗 Quick Links

- 🌐 [Hugging Face Spaces](https://huggingface.co/spaces)
- 📖 [Full Documentation](./HUGGINGFACE_DEPLOYMENT.md)
- 💻 [Source Code](./app.py)
- 📦 [Dependencies](./requirements.txt)
- 📜 [License](./LICENSE)
- 🐛 [Report Issues](https://github.com/YOUR_USERNAME/facebook-automation-agent/issues)

---

**Last Updated**: October 26, 2025
**Version**: 1.0.0
**Status**: Production Ready ✅
