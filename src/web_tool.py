import requests
from bs4 import BeautifulSoup

class MedicalWebSearchTool:
    def __init__(self, serpapi_key=None):
        self.serpapi_key = serpapi_key

    def wiki_fallback(self, query: str):
        params = {"action":"query","list":"search","srsearch": query, "format":"json"}
        resp = requests.get("https://en.wikipedia.org/w/api.php", params=params, timeout=10)
        try:
            data = resp.json()
        except:
            return {"title": None, "snippet": "No summary found.", "url": ""}
        if data.get("query", {}).get("search"):
            top = data["query"]["search"][0]
            title = top["title"]
            page_resp = requests.get("https://en.wikipedia.org/wiki/" + title.replace(" ", "_"), timeout=10)
            soup = BeautifulSoup(page_resp.text, "html.parser")
            p = soup.find("p")
            if p:
                text = p.get_text().strip()
                return {"title": title, "snippet": text[:800], "url": page_resp.url}
        return {"title": None, "snippet": "No summary found.", "url": ""}

    def run(self, query: str):
        # SerpAPI optional
        if self.serpapi_key:
            try:
                pass  # Placeholder
            except:
                print("SerpAPI failed, fallback to Wikipedia.")
        return self.wiki_fallback(query)
