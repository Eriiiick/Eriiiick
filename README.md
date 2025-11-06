# 👋 Hi, I'm Erick (aka Eriiiick)!

- 👀 I'm interested in **AI + Robotics**
- 🫱🏾‍🫲🏽 I'm looking to collaborate with you on AI stuff. Please say hi!
- 📫 How to reach me:
  - X.com - [x.com/AI_vs_ERICK](https://x.com/AI_vs_ERICK)
  - YouTube - [youtube.com/@Eriiiiiiiick](https://www.youtube.com/@Eriiiiiiiick)
  - LinkedIn - [linkedin.com/in/erick-boychuk](https://www.LinkedIn.com/in/erick-boychuk)

---

## 🤖 AI Job Search Tool

An AI-powered career assistant to help you find jobs, freelance work, or start your own business. Built with Python and Claude AI.

### 🚀 Features

- **Job Search**: Aggregate AI/ML jobs from multiple platforms (RemoteOK, Hacker News, etc.)
- **Freelance Finder**: Get strategies, service ideas, and platform guides for freelancing
- **Startup Ideas**: Explore validated micro-SaaS ideas or validate your own
- **AI Cover Letters**: Generate tailored cover letters (powered by Claude)
- **Proposal Generator**: Create winning freelance proposals
- **LinkedIn Posts**: Generate professional content to build your brand

### 📦 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Search for jobs
python main.py search-jobs --keywords "AI,Python,Remote"

# Explore freelance opportunities
python main.py freelance

# See startup ideas
python main.py startup --ideas

# Generate a cover letter
python main.py cover-letter

# Get the full guide
python main.py guide
```

### ⚙️ Setup (Optional)

For AI-powered features, create a `.env` file:

```bash
cp .env.example .env
# Add your Anthropic API key to .env
```

### 🎯 Commands

- `search-jobs` - Find AI/ML jobs from multiple sources
- `freelance` - Get freelance strategies and 10+ service ideas
- `startup` - Explore startup ideas or validate yours
  - `--ideas` - Show 8 validated micro-SaaS ideas
  - `--validate "your idea"` - Get AI analysis of your idea
- `cover-letter` - Generate tailored cover letters
- `proposal` - Generate freelance proposals
- `linkedin` - Generate LinkedIn posts
- `guide` - Show comprehensive getting started guide

### 💡 Use Cases

**Looking for a Job?**
```bash
python main.py search-jobs
python main.py cover-letter
```

**Want to Freelance?**
```bash
python main.py freelance
python main.py proposal
```

**Building a Startup?**
```bash
python main.py startup --ideas
python main.py startup --validate "AI tool for X"
```

### 🛠️ Tech Stack

- **Python 3.8+**
- **Typer** - CLI framework
- **Rich** - Beautiful terminal output
- **Anthropic Claude** - AI-powered features
- **aiohttp** - Async HTTP requests
- **BeautifulSoup4** - Web scraping

### 📚 Resources

The tool includes curated links to:
- Freelance platforms (Upwork, Fiverr, Toptal)
- Job boards (RemoteOK, Hacker News)
- Startup communities (Indie Hackers)
- And more!

### 🤝 Contributing

Feel free to open issues or submit PRs! This tool is designed to help people find opportunities in AI.

### 📄 License

MIT License - feel free to use and modify!

---

<!---
Eriiiick/Eriiiick is a ✨ special ✨ repository because its `README.md` (this file) appears on your GitHub profile.
You can click the Preview link to take a look at your changes.
--->
