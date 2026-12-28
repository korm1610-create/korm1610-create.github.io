import os, urllib.parse
TAG = "rinastudio-22"
RID = "5b93878f.dbe04aea.5b938790.4376833f"
def rk(url): q=urllib.parse.quote(url,safe=""); return f"https://hb.afl.rakuten.co.jp/hgc/{RID}/?pc={q}&m={q}"
def rk_isbn(i): return rk(f"https://books.rakuten.co.jp/search?isbnJan={i}")
def rk_q(q): return rk("https://books.rakuten.co.jp/search?sitem="+urllib.parse.quote(q))
def cover(i): return f"https://thumbnail.image.rakuten.co.jp/@0_mall/book/cabinet/{i[-4:]}/{i}.jpg?_ex=240x240"
def dp(i10): return f"https://www.amazon.co.jp/dp/{i10}?tag={TAG}"
def sr(q): return f"https://www.amazon.co.jp/s?k={urllib.parse.quote(q)}&tag={TAG}"

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic",sans-serif;background:linear-gradient(180deg,#eaf6ff 0%,#fff7fb 100%);color:#333;line-height:1.7}
header{background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.05);position:sticky;top:0;z-index:9}
.hd{max-width:1000px;margin:auto;display:flex;align-items:center;justify-content:space-between;padding:10px 16px}
.logo{font-weight:800;color:#2b4a8b;text-decoration:none;font-size:17px}
.nav a{margin-left:14px;color:#555;text-decoration:none;font-size:14px;font-weight:700}.nav a.on{color:#ff6fa5}
.hero{max-width:1000px;margin:auto;padding:34px 16px 10px}
.hero small{color:#ff6fa5;font-weight:800;letter-spacing:.1em}
.hero h1{margin:4px 0 6px;font-size:28px;color:#2b4a8b}.hero p{margin:0;color:#666}
main{max-width:1000px;margin:auto;padding:10px 16px 40px}
h2{margin:30px 0 12px;font-size:20px;color:#2b4a8b;display:flex;align-items:center;gap:8px}
h2 .lv{background:#ff6fa5;color:#fff;border-radius:999px;padding:2px 12px;font-size:13px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:14px}
.card{background:#fff;border-radius:18px;padding:16px 16px 14px;box-shadow:0 4px 14px rgba(43,74,139,.08);display:flex;flex-direction:column}
.card h3{margin:0 0 2px;font-size:16px}.card .en{font-size:12px;color:#888;margin-bottom:8px}
.card p{margin:0 0 12px;font-size:14px;color:#555;flex:1}
.tags{margin-bottom:10px}.tags span{display:inline-block;background:#eaf6ff;color:#2b4a8b;border-radius:999px;padding:1px 10px;font-size:12px;margin:0 4px 4px 0}
.btn{display:block;text-align:center;background:#ffb547;color:#fff;text-decoration:none;font-weight:800;border-radius:12px;padding:9px}
.btn:hover{opacity:.9}.btn.s{background:#7ab8ff}.btn.r{background:#bf0000}.bt{display:grid;grid-template-columns:1fr 1fr;gap:8px}.bt .btn{font-size:13px;padding:9px 4px}.cv{display:block;text-align:center;margin:-4px 0 10px}.cv img{height:150px;max-width:100%;object-fit:contain;border-radius:6px;box-shadow:0 2px 8px rgba(0,0,0,.12)}
.note{background:#fff;border-radius:14px;padding:12px 16px;font-size:13px;color:#666;margin-top:26px}
footer{text-align:center;font-size:12px;color:#888;padding:20px 16px 40px}
"""

def page(title, sub, en, active, sections):
    nav = "".join(f'<a href="{h}" class="{"on" if k==active else ""}">{t}</a>' for k,h,t in
                  [("kyozai","../kyozai/","おすすめ教材"),("hon","../hon/","おすすめの本"),("home","https://attaraiina.pages.dev/","教材室トップ")])
    body = ""
    for head, lv, items in sections:
        body += f'<h2>{head}' + (f' <span class="lv">{lv}</span>' if lv else '') + '</h2><div class="grid">'
        for it in items:
            tags = "".join(f"<span>{t}</span>" for t in it.get("tags", []))
            cls = "btn s" if it.get("search") else "btn"
            label = "Amazonで探す →" if it.get("search") else "Amazonで見る →"
            if it.get("isbn"):
                rl=rk_isbn(it["isbn"]); img=f'<a href="{rl}" target="_blank" rel="nofollow sponsored noopener" class="cv"><img src="{cover(it["isbn"])}" alt="{it["t"]}" loading="lazy" onerror="this.parentNode.style.display=&quot;none&quot;"></a>'
            else:
                rl=rk_q(it.get("q",it["t"])); img=""
            body += (f'<div class="card">{img}<h3>{it["t"]}</h3><div class="en">{it.get("en","")}</div>'
                     f'<div class="tags">{tags}</div><p>{it["d"]}</p><div class="bt">'
                     f'<a class="{cls}" href="{it["u"]}" target="_blank" rel="nofollow sponsored noopener">{label}</a>'
                     f'<a class="btn r" href="{rl}" target="_blank" rel="nofollow sponsored noopener">楽天で見る →</a></div></div>')
        body += "</div>"
    return f"""<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}｜あったらいいな教材室</title>
<meta name="description" content="{sub}">
<style>{CSS}</style></head><body>
<header><div class="hd"><a class="logo" href="https://attaraiina.pages.dev/">あったらいいな教材室</a><nav class="nav">{nav}</nav></div></header>
<section class="hero"><small>RECOMMENDED · PR</small><h1>{title}</h1><p>{sub}</p><p style="font-size:13px;color:#999">{en}</p></section>
<main>{body}
<div class="note">このページのリンクはAmazonアソシエイト・楽天アフィリエイトのリンクです（PR）。Amazonのアソシエイトとして、Rina Studioは適格販売により収入を得ています。表紙画像は楽天ブックスより。<br>
This page contains Amazon and Rakuten affiliate links. As an Amazon Associate, Rina Studio earns from qualifying purchases.</div>
</main><footer>© あったらいいな教材室 / Rina Japanese</footer></body></html>"""

KYOZAI = [
 ("入門・初級の教科書", "N5〜N4", [
  dict(t="初級日本語 げんき I［第3版］", en="GENKI I (3rd Edition)", tags=["N5","英語の説明つき","独学OK"],
       d="世界中の大学や日本語学校で使われている定番の教科書。会話・文法・読み書きをバランスよく学べます。音声はスマホアプリで聞けます。", u=dp("4789017303"), isbn="9784789017305"),
  dict(t="初級日本語 げんき I ワークブック［第3版］", en="GENKI I Workbook (3rd Edition)", tags=["N5","練習問題"],
       d="げんき I の課ごとの練習問題。教科書とセットで使うと、文法がしっかり身につきます。", u=dp("4789017311"), isbn="9784789017312"),
  dict(t="初級日本語 げんき II［第3版］", en="GENKI II (3rd Edition)", tags=["N4","英語の説明つき"],
       d="げんき I の続き。敬語や使役受身まで、初級の文法をひととおり学べます。", u=dp("478901732X"), isbn="9784789017329"),
  dict(t="みんなの日本語 初級I 第2版 本冊", en="Minna no Nihongo Elementary I (2nd Edition)", tags=["N5","教室向け"],
       d="日本の日本語学校でとても多く使われている教科書。説明は日本語だけなので、別売りの翻訳・文法解説（各言語版）と一緒に使うのがおすすめ。2025年から第3版も出ています。", u=dp("4883196038"), isbn="9784883196036"),
 ]),
 ("漢字・単語", "N5〜N3", [
  dict(t="KANJI LOOK AND LEARN", en="512 Kanji with Illustrations", tags=["N5〜N3","イラストで覚える"],
       d="イラストとストーリーで漢字の形と意味を覚えられる、げんきシリーズの漢字教材。基本の漢字512字と単語約3,500語。", u=dp("4789013499"), isbn="9784789013499"),
  dict(t="はじめての日本語能力試験 N5単語1000", en="1000 Essential Vocabulary for the JLPT N5", tags=["N5","音声つき","赤シート"],
       d="テーマごとに単語を覚えられる単語帳。例文の音声つきで、赤シートでかくして何度も練習できます。", u=dp("4872179811"), isbn="9784872179811"),
  dict(t="日本語総まとめ N3 漢字［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Kanji", tags=["N3","1日2ページ"],
       d="1日見開き2ページで、少しずつN3の漢字を学べるシリーズ。", u=dp("486639496X"), isbn="9784866394961"),
  dict(t="日本語総まとめ N3 語彙［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Vocabulary", tags=["N3","1日2ページ"],
       d="N3によく出る単語を、場面ごとにまとめて覚えられます。", u=dp("4866395028"), isbn="9784866395029"),
 ]),
 ("文法・JLPT対策", "N3", [
  dict(t="日本語総まとめ N3 文法［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Grammar", tags=["N3","模擬試験つき"],
       d="N3の文法を短い期間でまとめて学べる定番シリーズ。模擬試験も入っています。", u=dp("4866395087"), isbn="9784866395081"),
  dict(t="A Dictionary of Basic Japanese Grammar［第2版］", en="日本語基本文法辞典 (2nd Edition)", tags=["初級〜","辞書","先生にも"],
       d="学習者にも先生にも長く愛されている、英語で読める文法の辞典。2025年に改訂版が出ました。", u=dp("4789019098"), isbn="9784789019095"),
  dict(t="新完全マスター文法 N3", en="Shin Kanzen Master N3 Grammar", tags=["N3"],
       d="JLPT対策の定番シリーズ。レベルや分野を選んで探せます。", u=sr("新完全マスター 文法 N3"), q="新完全マスター 文法 N3", search=True),
 ]),
]

HON = [
 ("やさしい読みもの（多読）", "入門〜初級", [
  dict(t="レベル別日本語多読ライブラリー レベル1", en="Japanese Graded Readers Level 1", tags=["初級","音声つき"],
       d="日本語のレベルに合わせて、気軽に楽しく読める読みものシリーズ。入門から中級まで5つのレベルがあります。", u=dp("4866398965"), isbn="9784866398969"),
  dict(t="にほんご多読ブックス", en="Japanese Graded Readers (Taishukan)", tags=["入門〜中級","セット"],
       d="昔話や日本の文化など、いろいろなお話がレベル別にそろった読みもの。図書館や日本語クラスでもよく使われています。", u=sr("にほんご多読ブックス"), q="にほんご多読ブックス", search=True),
  dict(t="げんき多読ブックス", en="GENKI Japanese Readers", tags=["初級","げんきと一緒に"],
       d="げんきで習った文法や単語で読める読みもの。教科書のあとに読むのにぴったり。", u=sr("げんき多読ブックス"), q="げんき多読ブックス", search=True),
 ]),
 ("日本の文化を知る本", "", [
  dict(t="日本の文化・生活をやさしく紹介する本", en="Books about Japanese culture", tags=["文化","読みもの"],
       d="日本の行事や生活の習慣など、日本の文化を知りたい人向けの本を探せます。", u=sr("日本文化 紹介 本 やさしい日本語"), q="日本文化 紹介 本 やさしい日本語", search=True),
 ]),
 ("先生向けの本", "", [
  dict(t="日本語教育の入門書", en="For Japanese teachers", tags=["先生向け"],
       d="これから日本語を教える人、教え方を見直したい人向けの本を探せます。", u=sr("日本語教育 入門 本"), q="日本語教育 入門 本", search=True),
  dict(t="授業で使えるアクティビティの本", en="Classroom activity ideas", tags=["先生向け","授業のアイデア"],
       d="ゲームやペアワークなど、授業ですぐ使える活動のアイデア集を探せます。", u=sr("日本語 授業 アクティビティ アイディア集"), q="日本語 授業 アクティビティ アイディア集", search=True),
 ]),
]

base = os.path.dirname(os.path.abspath(__file__))
for slug, title, sub, en, secs in [
  ("kyozai","おすすめの日本語教材","日本語の先生が、レベル別におすすめの教科書・単語帳・文法書を選びました。","Recommended Japanese textbooks by level, picked by a native Japanese teacher.",KYOZAI),
  ("hon","おすすめの本","日本語学習者のための読みものと、日本語の先生におすすめの本です。","Graded readers for learners and books for Japanese teachers.",HON)]:
    os.makedirs(os.path.join(base,slug),exist_ok=True)
    open(os.path.join(base,slug,"index.html"),"w").write(page(title,sub,en,slug,secs))
print("ok")
