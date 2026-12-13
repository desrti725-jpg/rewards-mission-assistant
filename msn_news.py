
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import html
from datetime import datetime

def get_msn_news(limit=20):
    url = "https://www.bing.com/news/search?" + urllib.parse.urlencode({
        "q": "site:msn.com",
        "format": "rss",
        "setlang": "id-id",
        "cc": "ID"
    })

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=25) as response:
        root = ET.fromstring(response.read())

    articles = []

    for item in root.findall("./channel/item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        source = item.findtext("source", "MSN").strip()

        if title and link:
            articles.append({
                "title": title,
                "link": link,
                "source": source
            })

        if len(articles) >= limit:
            break

    return articles


def main():
    print("MICROSOFT START / MSN NEWS")
    print("Tanggal:", datetime.now().strftime("%d-%m-%Y"))
    print("=" * 40)

    try:
        articles = get_msn_news()

        if not articles:
            print("Belum ada berita tersedia.")
            return

        page = [
            "<html><head><meta charset='utf-8'>",
            "<meta name='viewport' content='width=device-width, initial-scale=1'>",
            "<title>MSN News Reader</title></head><body>",
            "<h1>Daftar Berita MSN</h1>"
        ]

        for i, article in enumerate(articles, 1):
            title = html.escape(article["title"])
            link = html.escape(article["link"], quote=True)

            print(f"{i}. {article['title']}")
            print(article["link"])

            page.append(
                f"<h3>{i}. <a href='{link}'>{title}</a></h3>"
            )

        page.append("</body></html>")

        with open("news.html", "w", encoding="utf-8") as file:
            file.write("\n".join(page))

        print("Berhasil! File news.html dibuat.")

    except Exception as error:
        print("Gagal mengambil berita:", error)


if __name__ == "__main__":
    main()
