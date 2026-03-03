import requests
import json
import os

from dotenv import load_dotenv

load_dotenv()
def scrape_website(url):
    print("Scraping website...")
    jina_url=f"https://r.jina.ai/{url}"
    response = requests.get(jina_url)
    data = response.text
    return data

def summarize_text(text):
    print("Summarizing text...")
    api_key=os.getenv("GROQ_API_KEY")
    url="https://api.groq.com/openai/v1/chat/completions"
    headers={
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}"
    }
    payload={
        "model": "openai/gpt-oss-120b",
        "messages": [{
            "role": "system",
            "content": "You are a tech analyst. Summarize the following text into 3 key bullet points."},{"role": "user", "content": text[:8000]}]
    }
    response = requests.post(url, headers=headers, json=payload)
    print(response.status_code)
    print(response.text)
    data = response.json()
    
    return data["choices"][0]["message"]["content"]

def send_telegram_message(message):
    print("Sending Telegram message...")
    bot_token=os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id=os.getenv("TELEGRAM_CHAT_ID")
    url=f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload={
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "Markdown"
    }
    requests.post(url, json=payload)

if __name__ == "__main__":
    url = "https://news.ycombinator.com/"
    text = scrape_website(url)
    summary = summarize_text(text)
    send_telegram_message(f"*Daily Tech Update*\n\n{summary}")

    print("Done!")