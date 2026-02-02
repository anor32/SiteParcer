import urllib
from collections import deque
import re

from bs4 import BeautifulSoup


class Crawler:
    def __init__(self, url):
        self.base_url = url
        self.main_domain = urllib.parse.urlparse(url).netloc

    def _normalize_url(self, url):
        if not url or not url.startswith(('http://', 'https://')):
            return None
        parsed = urllib.parse.urlparse(url)
        path = parsed.path.strip().lower()

        if parsed.netloc != self.main_domain:
            return None

        if path.endswith('/index.html') or path.endswith('.html'):
            path = re.sub(r'(/index)?\.html$', '', path)

        if path.endswith('/'):
            path = path[:-1]

        normalized_url = parsed.scheme + '://' + self.main_domain + path
        return normalized_url

    def crawl(self, data_process_func, connector, max_pages=15,chtml = None):
        visited = set()
        start_url = [self._normalize_url(self.base_url)]
        q = deque(start_url)
        in_queue = set(start_url)
        results_list = []
        seen_links = set()

        while q and len(visited) < max_pages:
            current_url = q.popleft()
            in_queue.remove(current_url)
            if current_url in visited:
                continue

            visited.add(current_url)
            html = connector.connect(current_url)

            if not html:
                continue
            print('Обработка страницы', current_url)
            if chtml:
                print('here')
                soup = BeautifulSoup(chtml, 'lxml')

            else:
                soup = BeautifulSoup(html, 'lxml')
            for link in soup.find_all('a'):
                href = link.get('href')

                if not href or  href in seen_links:
                    continue
                seen_links.add(href)

                absolute_url = urllib.parse.urljoin(current_url, href)

                normalized_url = self._normalize_url(absolute_url)

                if normalized_url and normalized_url not in visited and normalized_url not in in_queue:
                    q.append(normalized_url)
                    in_queue.add(normalized_url)
            if chtml:
                print('here3232')
                site_data = data_process_func(chtml)
            else:
                site_data = data_process_func(html)
            if site_data['emails'] or site_data['phones']:
                site_data['url'] = current_url
                results_list.append(site_data)

        return results_list