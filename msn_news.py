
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

        if title and link:
            articles.append({
                "title": title,
                "link": link
            })

        if len(articles) >= limit:
            break

    return articles


def main():
    print("BING REWARDS MISSION ASSISTANT")
    print("Tanggal:", datetime.now().strftime("%d-%m-%Y"))

    articles = []

    try:
        articles = get_msn_news()
        print("Berita berhasil diambil:", len(articles))
    except Exception as error:
        print("Gagal mengambil berita:", error)

    page = [
        "<!DOCTYPE html>",
        "<html lang='id'>",
        "<head>",
        "<meta charset='UTF-8'>",
        "<meta name='viewport' content='width=device-width, initial-scale=1'>",
        "<title>Bing Rewards Assistant</title>",
        """
        <style>
        body {
            font-family: Arial, sans-serif;
            background: #f3f6fb;
            color: #172033;
            padding: 18px;
            line-height: 1.6;
        }
        main {
            max-width: 750px;
            margin: auto;
        }
        section {
            background: white;
            padding: 18px;
            margin-bottom: 18px;
            border-radius: 14px;
        }
        input[type=search] {
            width: 95%;
            padding: 13px;
            border: 1px solid #aaa;
            border-radius: 8px;
            font-size: 16px;
        }
        button, .link {
            display: inline-block;
            padding: 12px 17px;
            background: #1769d2;
            color: white;
            border: 0;
            border-radius: 8px;
            text-decoration: none;
            margin-top: 10px;
        }
        label {
            display: block;
            margin: 12px 0;
        }
        li {
            margin-bottom: 18px;
        }
        </style>
        """,
        "</head><body><main>",

        "<h1>Bing Rewards Mission Assistant</h1>",

        f"<p>Update: {datetime.now().strftime('%d-%m-%Y %H:%M')}</p>",

        "<section>",
        "<h2>1. Pencarian Bing</h2>",
        "<p>Masukkan topik yang ingin kamu cari.</p>",
        "<form action='https://www.bing.com/search' method='get' target='_blank'>",
        "<input type='search' name='q' placeholder='Cari sesuatu di Bing' required>",
        "<br><button type='submit'>Cari di Bing</button>",
        "</form>",
        "<a class='link' href='https://rewards.bing.com/' target='_blank'>Buka Microsoft Rewards</a>",
        "</section>",

        "<section>",
        "<h2>2. Checklist Misi Harian</h2>",
        "<label><input type='checkbox'> Periksa misi Microsoft Rewards</label>",
        "<label><input type='checkbox'> Lakukan pencarian Bing secara manual</label>",
        "<label><input type='checkbox'> Baca berita MSN</label>",
        "<label><input type='checkbox'> Periksa poin Rewards</label>",
        "</section>",

        "<section>",
        "<h2>3. Berita Terbaru MSN</h2>",
        "<ol>"
    ]

    if articles:
        for article in articles:
            title = html.escape(article["title"])
            link = html.escape(article["link"], quote=True)

            page.append(
                f"<li><a href='{link}' target='_blank'>{title}</a></li>"
            )
    else:
        page.append("<li>Berita belum tersedia. Coba jalankan kembali nanti.</li>")

    page.extend([
        "</ol>",
        "</section>",
        "<p>Gunakan pencarian secara manual dan ikuti ketentuan Microsoft Rewards.</p>",
        "</main></body></html>"
    ])

    with open("news.html", "w", encoding="utf-8") as file:
        file.write("\n".join(page))

    print("Berhasil membuat news.html")


if __name__ == "__main__":
    main()
