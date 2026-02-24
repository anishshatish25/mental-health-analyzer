import requests
import os
import csv
import re
from dotenv import load_dotenv
from textblob import TextBlob

load_dotenv()

def auth():
    return os.environ.get("MASTODON_TOKEN")

def get_instance():
    return os.environ.get("MASTODON_INSTANCE", "https://mastodon.social")

def create_headers(token):
    return {"Authorization": f"Bearer {token}"}

def search_user(username, headers, instance):
    url = f"{instance}/api/v2/search"
    params = {"q": username, "type": "accounts", "limit": 1}
    response = requests.get(url, headers=headers, params=params)
    print(f"Search Response Code: {response.status_code}")
    if response.status_code != 200:
        raise Exception(f"Error: {response.status_code}, {response.text}")
    return response.json()

def get_user_posts(user_id, headers, instance, limit=40):
    url = f"{instance}/api/v1/accounts/{user_id}/statuses"
    params = {"limit": limit}
    response = requests.get(url, headers=headers, params=params)
    print(f"Posts Response Code: {response.status_code}")
    if response.status_code != 200:
        raise Exception(f"Error: {response.status_code}, {response.text}")
    return response.json()

def clean_html(text):
    from html import unescape
    text = unescape(text)
    text = re.sub('<[^<]+?>', '', text)
    return text.strip()

def analyze_sentiment(posts):
    sentiments = []
    for post in posts:
        text = str(post).lower()
        text = re.sub(r'http\S+', '', text)
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        if polarity > 0.1:
            sentiment = "Positive"
        elif polarity < -0.1:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"
        
        sentiments.append({
            'text': text[:50] + '...',
            'polarity': round(polarity, 3),
            'sentiment': sentiment
        })
    
    return sentiments

# Main program
token = auth()
instance = get_instance()

if not token:
    print("Error: MASTODON_TOKEN not found in .env file")
    exit(1)

headers = create_headers(token)

username = input("Enter Mastodon username (without @): ")

try:
    print(f"\n🔍 Searching for user: {username}")
    search_result = search_user(username, headers, instance)
    
    if not search_result.get('accounts'):
        print(f"❌ User '{username}' not found!")
        exit(1)
    
    user = search_result['accounts'][0]
    user_id = user['id']
    print(f"✅ Found user: @{user['username']} (ID: {user_id})")
    
    print(f"\n📥 Fetching posts...")
    posts = get_user_posts(user_id, headers, instance)
    
    if not posts:
        print("❌ No posts found for this user!")
        exit(1)
    
    print(f"✅ Retrieved {len(posts)} posts")
    
    # Save to CSV
    csvFile = open("data.csv", 'w', newline="", encoding="utf-8")
    csvWriter = csv.writer(csvFile)
    csvWriter.writerow(['Id', 'PostText'])
    
    post_texts = []
    for index, post in enumerate(posts, 1):
        text = clean_html(post['content'])
        post_texts.append(text)
        row = [index, text]
        csvWriter.writerow(row)
    
    csvFile.close()
    print(f"✅ Data saved to data.csv")
    
    # Analyze Mental Health
    print(f"\n🧠 Analyzing mental health...")
    sentiments = analyze_sentiment(post_texts)
    
    positive = sum(1 for s in sentiments if s['sentiment'] == 'Positive')
    negative = sum(1 for s in sentiments if s['sentiment'] == 'Negative')
    neutral = sum(1 for s in sentiments if s['sentiment'] == 'Neutral')
    
    total = len(sentiments)
    positive_pct = (positive / total) * 100
    negative_pct = (negative / total) * 100
    neutral_pct = (neutral / total) * 100
    
    print("\n" + "=" * 60)
    print("MENTAL HEALTH ANALYSIS REPORT")
    print("=" * 60)
    print(f"\n👤 User: @{user['username']}")
    print(f"📊 Total Posts Analyzed: {total}")
    print(f"\n💭 Sentiment Distribution:")
    print(f"  ✅ Positive: {positive} ({positive_pct:.1f}%)")
    print(f"  ⚪ Neutral:  {neutral} ({neutral_pct:.1f}%)")
    print(f"  ❌ Negative: {negative} ({negative_pct:.1f}%)")
    
    print(f"\n🧠 Mental Health Score: ", end="")
    if positive_pct > 60:
        print("GOOD ✅")
        print("   The user shows predominantly positive sentiment.")
    elif positive_pct > 40:
        print("MODERATE ⚠️")
        print("   The user shows mixed sentiment patterns.")
    else:
        print("CONCERNING ❌")
        print("   The user shows predominantly negative sentiment.")
    
    print("\n" + "=" * 60)
    print("\n📝 Sample Analysis (First 5 posts):")
    print("-" * 60)
    for i, s in enumerate(sentiments[:5], 1):
        print(f"\n{i}. {s['text']}")
        print(f"   Polarity: {s['polarity']} | Sentiment: {s['sentiment']}")
    
    print("\n" + "=" * 60)
    print("\n✅ Analysis complete!")
    
except Exception as e:
    print(f"❌ Error: {e}")
