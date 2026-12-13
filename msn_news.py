
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import html
import random
from datetime import datetime

TOPICS = [
    "berita Indonesia", "teknologi terbaru",
    "sejarah Indonesia", "wisata Indonesia",
    "resep masakan sederhana", "manfaat olahraga",
    "fakta hewan", "planet tata surya",
    "makanan khas Palembang", "budaya Indonesia",
    "tips belajar bahasa Inggris", "tanaman hias",
    "olahraga bulu tangkis", "sejarah dunia",
    "manfaat membaca buku", "tempat wisata dunia",
    "penemuan ilmiah", "hewan langka",
    "cara membuat kompos", "energi matahari",
    "gunung Indonesia", "danau Indonesia",
    "manfaat tidur cukup", "teknologi komputer",
    "resep makanan sehat", "kerajinan tradisional",
    "tips hemat listrik", "fakta tentang laut",
    "alat musik tradisional", "sejarah kerajaan",
    "cara merawat kucing", "jenis ikan air tawar",
    "bunga Indonesia", "olahraga dunia",
    "museum Indonesia", "cuaca Indonesia",
    "manfaat minum air putih", "sayuran sehat",
    "cara menghemat air", "wisata Sumatera Selatan",
    "sejarah internet", "penemu terkenal",
    "cara menanam cabai", "hewan laut",
    "budaya Nusantara", "makanan tradisional",
    "tips menjaga kebersihan", "sumber energi",
    "fakta tentang lebah", "pulau Indonesia"
]

def get_msn_news(limit=20):
    url = "https://www.bing.com/news/search?" + urllib.parse.urlencode({
        "q": "site:msn.com",
        "format": "rss",
        "setlang": "id-id",
        "cc": "ID"
    })

    request = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request, timeout=25) as response:
        root = ET.fromstring(response.read())

    articles = []
    for item in root.findall("./channel/item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        if title and link:
            articles.append({"title": title, "link": link})
        if len(articles) >= limit:
            break

    return articles

def main():
    today = datetime.now()
    rng = random.Random(today.strftime("%Y-%m-%d"))
    daily_topics = rng.sample(TOPICS, 30)

    articles = []
    try:
        articles = get_msn_news()
        print("Berita MSN:", len(articles))
    except Exception as error:
        print("Gagal mengambil berita:", error)

    page = [
        "<!DOCTYPE html>",
        "<html lang='id'><head>",
        "<meta charset='UTF-8'>",
        "<meta name='viewport' content='width=device-width, initial-scale=1'>",
        "<title>Bing Rewards Assistant</title>",
        "<style>",
        "body{font-family:Arial;background:#f3f6fb;padding:18px;line-height:1.6}",
        "main{max-width:750px;margin:auto}",
        "section{background:white;padding:18px;margin-bottom:18px;border-radius:14px}",
        "li{margin-bottom:14px}",
        "a{color:#1456c0}",
        "</style></head><body><main>",
        "<h1>Bing Rewards Mission Assistant</h1>",
        f"<p>Tanggal: {today.strftime('%d-%m-%Y')}</p>",
        "<section><h2>1. Microsoft Rewards</h2>",
        "<a href='https://rewards.bing.com/'>Buka Rewards</a></section>",
        "<section><h2>2. Pencarian Bing Hari Ini</h2>",
        "<p>30 topik pencarian. Klik satu per satu untuk mencari secara manual.</p><ol>"
    ]

    for topic in daily_topics:
        url = "https://www.bing.com/search?" + urllib.parse.urlencode({"q": topic})
        page.append(
            f"<li><a href='{html.escape(url, quote=True)}' target='_blank'>{html.escape(topic)}</a></li>"
        )

    page.extend([
        "</ol></section>",
        "<section><h2>3. Checklist Harian</h2>",
        "<p>☐ Periksa misi Rewards</p>",
        "<p>☐ Pencarian Bing</p>",
        "<p>☐ Baca berita MSN</p>",
        "<p>☐ Periksa poin Rewards</p></section>",
        "<section><h2>4. Berita MSN Terbaru</h2><ol>"
    ])

    if articles:
        for article in articles:
            page.append(
                f"<li><a href='{html.escape(article['link'], quote=True)}' target='_blank'>{html.escape(article['title'])}</a></li>"
            )
    else:
        page.append("<li>Berita belum tersedia.</li>")

    page.extend([
        "</ol></section>",
        "<p>Pencarian dilakukan secara manual. Poin tidak dijamin.</p>",
        "</main></body></html>"
    ])

    with open("news.html", "w", encoding="utf-8") as file:
        file.write("\n".join(page))

    print("Berhasil membuat news.html")

if __name__ == "__main__":
    main()
