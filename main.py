import os
import random
import tweepy

CONSUMER_KEY = os.environ.get("TW_CONSUMER_KEY")
CONSUMER_SECRET = os.environ.get("TW_CONSUMER_SECRET")
ACCESS_TOKEN = os.environ.get("TW_ACCESS_TOKEN")
ACCESS_TOKEN_SECRET = os.environ.get("TW_ACCESS_TOKEN_SECRET")

client = tweepy.Client(
    consumer_key=CONSUMER_KEY,
    consumer_secret=CONSUMER_SECRET,
    access_token=ACCESS_TOKEN,
    access_token_secret=ACCESS_TOKEN_SECRET,
    wait_on_rate_limit=True
)

URL = "https://active-gyoseisyosi.com"
HASHTAGS = [
    "#自動車登録", "#名義変更", "#車屋さんと繋がりたい",
    "#中古車販売", "#車業界", "#行政書士", "#業務効率化", "#車検"
]

def load_posts():
    with open("posts.txt", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def build_post():
    posts = load_posts()
    text = random.choice(posts)
    tags = random.sample(HASHTAGS, k=random.randint(3, 5))
    return f"{text}\n{URL}\n{' '.join(tags)}"

def post_to_x():
    text = build_post()
    try:
        resp = client.create_tweet(text=text)
        print("投稿成功:", resp)
    except Exception as e:
        print("投稿失敗:", e)

if __name__ == "__main__":
    post_to_x()
