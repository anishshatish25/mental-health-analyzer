# Mental Health Analyzer

A machine learning application that analyzes mental health based on social media posts from Mastodon.

## 🎯 Features

- Fetches user posts from Mastodon
- Performs sentiment analysis on posts
- Predicts mental health indicators (Positive/Negative/Neutral)
- Generates detailed mental health reports

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/anishshatish25/mental-health-analyzer.git
cd mental-health-analyzer
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your Mastodon API token:
```
MASTODON_TOKEN=your_token_here
MASTODON_INSTANCE=https://mastodon.social
```

## 🔑 Getting Mastodon API Token

1. Go to https://mastodon.social
2. Sign up for a free account
3. Go to Settings → Development → New Application
4. Set application name and check "read" scope
5. Copy your access token

## 📖 Usage

Run the program:
```bash
python mental_health_analyzer.py
```

Enter a Mastodon username when prompted (e.g., `Gargron`, `feditips`)

## 📊 Output

The program will:
- Fetch user's recent posts
- Save data to `data.csv`
- Analyze sentiment of each post
- Display mental health report with:
  - Sentiment distribution (Positive/Negative/Neutral %)
  - Mental health score (GOOD/MODERATE/CONCERNING)
  - Sample post analysis

## 🛠️ Technologies Used

- Python 3.x
- Mastodon API
- TextBlob (Sentiment Analysis)
- pandas (Data Processing)

## 📝 License

MIT License

## 👤 Author

**Anish Shatish**
- GitHub: [@anishshatish25](https://github.com/anishshatish25)
