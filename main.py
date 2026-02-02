from typing import Type
from connectors import SiteConnector
from crawlers import Crawler
from parcers import Parser


class MainParser:
    def __init__(self, crawler: Type[Crawler], parser: Parser, url: str, connector: SiteConnector):
        self.parser = parser
        self.connector = connector
        self.base_url = url
        self.crawler = crawler(url)

    def main(self, max_pages=15) -> list[dict[str, list[str] | str]]:
        res = self.crawler.crawl(self.parser.parse, self.connector, max_pages=max_pages)
        return res
