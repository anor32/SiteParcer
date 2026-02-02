from collections.abc import Callable
from typing import Dict, List, Union, Type

import requests

from requests import ReadTimeout

from crawlers import Crawler
from parcers import EmailAndPhoneParser , Parser


class SiteConnector:

    def connect(self, url: str) -> str | None:
        try:
            response = requests.get(url)

            if 200 <= response.status_code < 300:
                return response.text
        except ReadTimeout:
            print("Превышено время ожидания")
        except Exception:
            print('ошибка подключения')
            return None


class MainParser:
    def __init__(self, crawler:Type[Crawler], parser:Parser, url:str, connector:SiteConnector) :
        self.parser = parser
        self.connector = connector
        self.base_url = url
        self.crawler = crawler(url)

    def main(self,max_pages=15) ->  list[dict[str, list[str] | str]]:
        res = self.crawler.crawl(self.parser.parse, self.connector,max_pages=max_pages)
        return res


if __name__ == '__main__':
    url = 'https://habr.com/ru/articles/110731'
    url2 = 'https://codeby.net/threads/metody-obkhoda-zashchity-ot-avtomatizirovannogo-po-v-brauzere-chrome-pod-upravleniyem-selenium-v-python.81358/'
    url3 = 'https://books.toscrape.com'
    parser = EmailAndPhoneParser()
    site_conn = SiteConnector()
    main = MainParser(Crawler, parser, url, site_conn)

    # res = main.main(145)


