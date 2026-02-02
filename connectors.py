

import requests
from requests import ReadTimeout


class SiteConnector:

    def create_session(self):
        session = requests.Session()
        session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
            'Accept': 'text/html,application/xhtml+xml',
            'Accept-Language': 'ru-RU,ru;q=0.9,en-US;q=0.8',
        })
        return session

    def connect(self, url: str) -> str | None:
        try:
            with self.create_session() as session:
                response = session.get(url)
                if 200 <= response.status_code < 300:
                    return response.text
                if response.status_code == 400:
                    print('неверный запрос 400')
                    return None
                if response.status_code == 404:
                    print( 'Страница Не найдена 404')
                    return None

        except ReadTimeout:
            print("Превышено время ожидания")
        except Exception:
            print('ошибка подключения')
            return None
