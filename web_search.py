import requests
from bs4 import BeautifulSoup
from duckduckgo_search import DDGS
import nltk
from nltk.tokenize import sent_tokenize
import time

try:
    nltk.data.find("tokenizers/punkt")
except LookupError:
    nltk.download("punkt")

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) LegendaryAI/1.0"

def fetch_text_from_url(url, timeout=6):
    headers = {"User-Agent": USER_AGENT}
    try:
        r = requests.get(url, headers=headers, timeout=timeout)
        r.raise_for_status()
    except:
        return ""
    soup = BeautifulSoup(r.text, "html.parser")
    for s in soup(["script","style","noscript","header","footer","svg","img"]):
        s.decompose()
    paragraphs = [p.get_text(strip=True) for p in soup.find_all("p") if p.get_text(strip=True)]
    return "\n\n".join(paragraphs)[:20000]

def summarize_text_abstract(text, max_sentences=4):
    if not text:
        return ""
    sents = sent_tokenize(text)
    chosen = []
    for s in sents:
        if len(s.strip()) > 20:
            chosen.append(s.strip())
        if len(chosen) >= max_sentences:
            break
    return " ".join(chosen) if chosen else (sents[0] if sents else "")

def web_search_and_abstract(query, max_results=5, per_site_sentences=3, pause=1.0):
    ddgs = DDGS()
    results = list(ddgs.text(query, max_results=max_results))
    out = []
    if not results:
        return out
    for r in results:
        url = r.get("href") or r.get("url") or r.get("link")
        title = r.get("title") or ""
        text = fetch_text_from_url(url)
        summary = summarize_text_abstract(text, max_sentences=per_site_sentences)
        out.append({"title": title, "url": url, "summary": summary})
        time.sleep(pause)
    return out
