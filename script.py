import typer

from crawlers import Crawler
from main import MainParser, SiteConnector
from parcers import EmailAndPhoneParser

app = typer.Typer()

@app.command()
def parse_site(
        url: str = typer.Option(0,"--url", "-u", help="URL сайта для парсинга"),
        max_pages:int = typer.Option(15,'-p', help='Ограничение на количество страниц')):

        parser = EmailAndPhoneParser()
        site_conn = SiteConnector()
        main = MainParser(Crawler, parser, url, site_conn)
        res =  main.main(max_pages)
        print(res)

if __name__ == "__main__":
    typer.run(parse_site)