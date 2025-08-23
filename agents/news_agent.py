from agents.base import BaseAgent
from core.report_generator import generate_report
from core.enrichment import enrich_news_event
from llm.summarizer import summarize_text
import feedparser

class NewsAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config=config)

    def fetch(self):
        print("[NewsAgent] Fetching latest security headlines...")
        feed = feedparser.parse("https://www.securityweek.com/feed")
        return feed.entries[:5]

    def normalize(self, raw_data):
        normalized_data = []
        for entry in raw_data:
            print(f"[NewsAgent] Processing: {entry.title}")
            summary = summarize_text(entry.summary)
            enriched = enrich_news_event({
                "title": entry.title,
                "summary": summary,
                "link": entry.link,
                "published": entry.published,
            })
            normalized_data.append(enriched)
        return normalized_data

    def report(self, normalized_data):
        for data in normalized_data:
            report = generate_report(data)
            print("[NewsAgent] Report Generated:")
            print(report)

    def run(self):
        raw_data = self.fetch()
        normalized_data = self.normalize(raw_data)
        self.report(normalized_data)

if __name__ == "__main__":
    config = {"name": "NewsAgent"}
    NewsAgent(config).run()
