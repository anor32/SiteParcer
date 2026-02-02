from abc import abstractmethod, ABC
import re
from typing import Dict, List, Any

from bs4 import BeautifulSoup


class Parser(ABC):
    @abstractmethod
    def parse(self, page):
        pass



class EmailAndPhoneParser(Parser):
    def _normalize_phone(self, phone:str)->str:
        phone = phone.strip()
        correct_phone = ''
        for i in phone:
            if i.isdigit():
                correct_phone += i
        return correct_phone

    def _validate_phone(self, phone:str)->bool:
        validate_phone_pattern = re.compile(r'^[78]\d{9,10}$')

        if len(phone) > 11:
            return False

        if len(set(phone[1:4])) == 1:
            return  False

        if not validate_phone_pattern.match(phone):
            return False

        return True

    def parse(self, page:str)-> dict[str, list[str] | list[str]]:

        soup = BeautifulSoup(page, 'lxml').getText()
        text = soup.strip()
        phone_pattern = re.compile(r'(?:\+7|8|7|\(\d{3,4}\))(?:[\s\-\(\)]*\d){6,12}')
        email_pattern = re.compile(r'\b[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+\b')
        phones = []
        seen = set()
        for phone in phone_pattern.findall(text):
            phone = self._normalize_phone(phone)
            if phone not in seen:
                seen.add(phone)
                if self._validate_phone(phone):
                    phones.append(phone)

        emails = set(email_pattern.findall(text))
        site_data = {'phones': phones, 'emails': list(emails)}

        return site_data