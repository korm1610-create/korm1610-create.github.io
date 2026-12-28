import os, urllib.parse
TAG = "rinastudio-22"
RID = "5b93878f.dbe04aea.5b938790.4376833f"
LANGS = ["ja", "en", "ko", "zh"]
LNAME = {"ja": "日本語", "en": "English", "ko": "한국어", "zh": "中文"}

def dp(i10): return f"https://www.amazon.co.jp/dp/{i10}?tag={TAG}"
def sr(q): return f"https://www.amazon.co.jp/s?k={urllib.parse.quote(q)}&tag={TAG}"
def rk(url):
    q = urllib.parse.quote(url, safe="")
    return f"https://hb.afl.rakuten.co.jp/hgc/{RID}/?pc={q}&m={q}"
def rk_q(q): return rk("https://books.rakuten.co.jp/search?sitem=" + urllib.parse.quote(q))
def cover(i): return f"https://thumbnail.image.rakuten.co.jp/@0_mall/book/cabinet/{i[-4:]}/{i}.jpg?_ex=240x240"
def T(ja, en, ko, zh): return {"ja": ja, "en": en, "ko": ko, "zh": zh}
def L(d):
    if isinstance(d, str): return d
    return "".join(f'<span class="l-{k}">{d.get(k, d["ja"])}</span>' for k in LANGS)

UI = {
 "amz": T("Amazonで見る","View on Amazon","Amazon에서 보기","在Amazon查看"),
 "amzs": T("Amazonで探す","Search Amazon","Amazon에서 찾기","在Amazon搜索"),
 "rak": T("楽天で見る","View on Rakuten","라쿠텐에서 보기","在乐天查看"),
 "nav_k": T("おすすめ教材","Textbooks","추천 교재","推荐教材"),
 "nav_h": T("おすすめの本","Books","추천 도서","推荐图书"),
 "nav_t": T("教材室トップ","Home","홈","首页"),
 "note": T("このページのリンクはAmazonアソシエイト・楽天アフィリエイトのリンクです（PR）。Amazonのアソシエイトとして、Rina Studioは適格販売により収入を得ています。表紙画像は楽天ブックスより。",
   "This page contains Amazon and Rakuten affiliate links (PR). As an Amazon Associate, Rina Studio earns from qualifying purchases. Cover images: Rakuten Books.",
   "이 페이지의 링크는 Amazon 어소시에이트 및 라쿠텐 제휴 링크입니다(PR). Amazon 어소시에이트로서 Rina Studio는 적격 구매로 수익을 얻습니다. 표지 이미지: 라쿠텐 북스.",
   "本页面包含Amazon联盟及乐天联盟链接（PR）。作为Amazon联盟成员，Rina Studio会从符合条件的购买中获得收入。封面图片来自乐天图书。"),
 "ship": T("※Amazon.co.jp・楽天は日本のお店です。海外への配送は商品によって異なります。",
   "* Amazon.co.jp and Rakuten are Japanese stores. International shipping depends on the item.",
   "※Amazon.co.jp・라쿠텐은 일본 쇼핑몰입니다. 해외 배송 가능 여부는 상품마다 다릅니다.",
   "※Amazon.co.jp和乐天是日本的网店，能否寄往海外因商品而异。"),
}

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:"Zen Maru Gothic","Hiragino Maru Gothic ProN","Yu Gothic","Malgun Gothic","Microsoft YaHei",sans-serif;background:linear-gradient(180deg,#eaf6ff 0%,#fff7fb 100%);color:#333;line-height:1.7}
.l-ja,.l-en,.l-ko,.l-zh{display:none}html[data-l=ja] .l-ja,html[data-l=en] .l-en,html[data-l=ko] .l-ko,html[data-l=zh] .l-zh{display:inline}
header{background:#fff;box-shadow:0 2px 10px rgba(0,0,0,.05);position:sticky;top:0;z-index:9}
.hd{max-width:1000px;margin:auto;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 16px;flex-wrap:wrap}
.logo{font-weight:800;color:#2b4a8b;text-decoration:none;font-size:17px}
.nav a{margin-left:12px;color:#555;text-decoration:none;font-size:14px;font-weight:700}.nav a.on{color:#ff6fa5}
.lang{display:flex;gap:4px;background:#f1f4fa;border-radius:999px;padding:3px}
.lang button{border:0;background:none;border-radius:999px;padding:4px 11px;font-size:12px;font-weight:700;color:#555;cursor:pointer;font-family:inherit}
.lang button.on{background:#fff;color:#2b4a8b;box-shadow:0 1px 4px rgba(0,0,0,.1)}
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
.tags{margin-bottom:10px}.tags .t{display:inline-block;background:#eaf6ff;color:#2b4a8b;border-radius:999px;padding:1px 10px;font-size:12px;margin:0 4px 4px 0}
.btn{display:block;text-align:center;background:#ffb547;color:#fff;text-decoration:none;font-weight:800;border-radius:12px;padding:9px 4px;font-size:13px}
.btn:hover{opacity:.9}.btn.s{background:#7ab8ff}.btn.r{background:#bf0000}
.bt{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.cv{display:block;text-align:center;margin:-4px 0 10px}.cv img{height:150px;max-width:100%;object-fit:contain;border-radius:6px;box-shadow:0 2px 8px rgba(0,0,0,.12)}
.note{background:#fff;border-radius:14px;padding:12px 16px;font-size:13px;color:#666;margin-top:26px}
footer{text-align:center;font-size:12px;color:#888;padding:20px 16px 40px}
"""

JS = """<script>
(function(){var ok=['ja','en','ko','zh'],l='ja';
try{var s=localStorage.getItem('attaraiina_lang');if(ok.indexOf(s)>=0)l=s;else{var n=(navigator.language||'').slice(0,2);if(ok.indexOf(n)>=0)l=n;}}catch(e){}
function set(x){document.documentElement.setAttribute('data-l',x);document.documentElement.lang=x;
document.querySelectorAll('.lang button').forEach(function(b){b.classList.toggle('on',b.getAttribute('data-l')===x)});
try{localStorage.setItem('attaraiina_lang',x)}catch(e){}}
document.querySelectorAll('.lang button').forEach(function(b){b.onclick=function(){set(b.getAttribute('data-l'))}});set(l);})();
</script>"""

def page(slug, title, sub, sections):
    nav = "".join(f'<a href="{h}" class="{"on" if k==slug else ""}">{L(UI[t])}</a>' for k,h,t in
                  [("kyozai","../kyozai/","nav_k"),("hon","../hon/","nav_h"),("home","https://attaraiina.pages.dev/","nav_t")])
    lang = "".join(f'<button data-l="{k}">{LNAME[k]}</button>' for k in LANGS)
    body = ""
    for head, lv, items in sections:
        body += f'<h2>{L(head)}' + (f' <span class="lv">{L(lv)}</span>' if lv else '') + '</h2><div class="grid">'
        for it in items:
            tags = "".join(f'<span class="t">{L(t)}</span>' for t in it.get("tags", []))
            if it.get("isbn"):
                rl = rk_q(it["isbn"])
                img = (f'<a href="{rl}" target="_blank" rel="nofollow sponsored noopener" class="cv">'
                       f'<img src="{cover(it["isbn"])}" alt="" loading="lazy" onerror="this.parentNode.style.display=&quot;none&quot;"></a>')
            else:
                rl = rk_q(it["q"]); img = ""
            amz = L(UI["amzs"] if it.get("q") else UI["amz"])
            cls = "btn s" if it.get("q") else "btn"
            body += (f'<div class="card">{img}<h3>{L(it["t"])}</h3><div class="en">{it.get("en","")}</div>'
                     f'<div class="tags">{tags}</div><p>{L(it["d"])}</p><div class="bt">'
                     f'<a class="{cls}" href="{it["u"]}" target="_blank" rel="nofollow sponsored noopener">{amz} →</a>'
                     f'<a class="btn r" href="{rl}" target="_blank" rel="nofollow sponsored noopener">{L(UI["rak"])} →</a></div></div>')
        body += "</div>"
    return f"""<!DOCTYPE html><html lang="ja" data-l="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title["ja"]}｜あったらいいな教材室</title>
<meta name="description" content="{sub["ja"]}">
<style>{CSS}</style></head><body>
<header><div class="hd"><a class="logo" href="https://attaraiina.pages.dev/">あったらいいな教材室</a><nav class="nav">{nav}</nav><div class="lang">{lang}</div></div></header>
<section class="hero"><small>RECOMMENDED · PR</small><h1>{L(title)}</h1><p>{L(sub)}</p></section>
<main>{body}
<div class="note">{L(UI["note"])}<br>{L(UI["ship"])}</div>
</main><footer>© あったらいいな教材室 / Rina Japanese</footer>{JS}</body></html>"""

ENG = T("英語の説明つき","English explanations","영어 설명","附英文说明")
SELF = T("独学OK","Self-study OK","독학 가능","可自学")
DRILL = T("練習問題","Exercises","연습 문제","练习题")
CLASS = T("教室向け","For classrooms","수업용","适合课堂")
AUDIO = T("音声つき","With audio","음성 포함","附音频")
DAY2 = T("1日2ページ","2 pages a day","하루 2쪽","每天2页")
TEACH = T("先生向け","For teachers","교사용","教师用")
BEG = T("初級","Beginner","초급","初级")

KYOZAI = [
 (T("入門・初級の教科書","Beginner textbooks","입문・초급 교과서","入门・初级教材"), "N5〜N4", [
  dict(t="初級日本語 げんき I［第3版］", en="GENKI I (3rd Edition)", tags=["N5",ENG,SELF], isbn="9784789017305", u=dp("4789017303"),
       d=T("世界中の大学や日本語学校で使われている定番の教科書。会話・文法・読み書きをバランスよく学べます。音声はスマホアプリで聞けます。",
           "A classic textbook used at universities and schools worldwide. Learn conversation, grammar, reading and writing in balance. Audio is on a smartphone app.",
           "전 세계 대학과 일본어 학교에서 쓰는 대표 교과서. 회화・문법・읽기・쓰기를 고르게 배울 수 있어요. 음성은 스마트폰 앱으로 들을 수 있어요.",
           "全球大学和日语学校广泛使用的经典教材，均衡学习会话、语法、读写。音频可用手机App收听。")),
  dict(t="初級日本語 げんき I ワークブック［第3版］", en="GENKI I Workbook (3rd Edition)", tags=["N5",DRILL], isbn="9784789017312", u=dp("4789017311"),
       d=T("げんき I の課ごとの練習問題。教科書とセットで使うと、文法がしっかり身につきます。",
           "Exercises for each lesson of GENKI I. Use it with the textbook to really master the grammar.",
           "겐키 I의 과별 연습 문제. 교과서와 함께 쓰면 문법이 확실히 익혀져요.",
           "《GENKI I》各课的练习题，与课本搭配使用，语法掌握更扎实。")),
  dict(t="初級日本語 げんき II［第3版］", en="GENKI II (3rd Edition)", tags=["N4",ENG], isbn="9784789017329", u=dp("478901732X"),
       d=T("げんき I の続き。敬語や使役受身まで、初級の文法をひととおり学べます。",
           "The sequel to GENKI I. Covers all beginner grammar, including keigo and causative-passive forms.",
           "겐키 I의 다음 권. 경어와 사역수동까지 초급 문법을 모두 배울 수 있어요.",
           "《GENKI I》的续篇，可学完包括敬语和使役被动在内的全部初级语法。")),
  dict(t="みんなの日本語 初級I 第2版 本冊", en="Minna no Nihongo Elementary I (2nd Edition)", tags=["N5",CLASS], isbn="9784883196036", u=dp("4883196038"),
       d=T("日本の日本語学校でとても多く使われている教科書。説明は日本語だけなので、別売りの翻訳・文法解説（各言語版）と一緒に使うのがおすすめ。2025年から第3版も出ています。",
           "One of the most used textbooks at language schools in Japan. It is all in Japanese, so use it with the separate translation & grammar notes. A 3rd edition is also out since 2025.",
           "일본의 일본어 학교에서 가장 많이 쓰는 교과서 중 하나. 설명이 일본어로만 되어 있어서, 따로 파는 번역・문법 해설(언어별)과 함께 쓰는 것을 추천해요. 2025년부터 제3판도 나와 있어요.",
           "日本的日语学校使用最多的教材之一。书中只有日语，建议搭配另售的翻译・语法解说（各语言版）一起使用。2025年起也有第3版。")),
 ]),
 (T("漢字・単語","Kanji & vocabulary","한자・단어","汉字・单词"), "N5〜N3", [
  dict(t="KANJI LOOK AND LEARN", en="512 Kanji with Illustrations", tags=["N5〜N3",T("イラストで覚える","Learn with pictures","그림으로 외우기","看图记忆")], isbn="9784789013499", u=dp("4789013499"),
       d=T("イラストとストーリーで漢字の形と意味を覚えられる、げんきシリーズの漢字教材。基本の漢字512字と単語約3,500語。",
           "A kanji book from the GENKI series. Remember kanji shapes and meanings with pictures and stories. 512 kanji and about 3,500 words.",
           "그림과 이야기로 한자의 모양과 뜻을 외울 수 있는 겐키 시리즈의 한자 교재. 기본 한자 512자와 단어 약 3,500개.",
           "GENKI系列的汉字教材，借助插图和故事记住汉字的字形和意思。收录512个基础汉字和约3,500个词。")),
  dict(t="はじめての日本語能力試験 N5単語1000", en="1000 Essential Vocabulary for the JLPT N5", tags=["N5",AUDIO,T("赤シート","Red sheet","빨간 시트","红色遮挡板")], isbn="9784872179811", u=dp("4872179811"),
       d=T("テーマごとに単語を覚えられる単語帳。例文の音声つきで、赤シートでかくして何度も練習できます。",
           "A vocabulary book organized by theme, with example-sentence audio and a red sheet for repeated practice.",
           "주제별로 단어를 외울 수 있는 단어장. 예문 음성이 있고, 빨간 시트로 가리고 반복 연습할 수 있어요.",
           "按主题记单词的单词书，附例句音频，可用红色遮挡板遮住反复练习。")),
  dict(t="日本語総まとめ N3 漢字［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Kanji", tags=["N3",DAY2], isbn="9784866394961", u=dp("486639496X"),
       d=T("1日見開き2ページで、少しずつN3の漢字を学べるシリーズ。","Learn N3 kanji little by little, two pages a day.","하루 2쪽씩 조금씩 N3 한자를 배우는 시리즈.","每天2页，一点点学习N3汉字的系列。")),
  dict(t="日本語総まとめ N3 語彙［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Vocabulary", tags=["N3",DAY2], isbn="9784866395029", u=dp("4866395028"),
       d=T("N3によく出る単語を、場面ごとにまとめて覚えられます。","Learn common N3 words grouped by situation.","N3에 자주 나오는 단어를 장면별로 정리해서 외울 수 있어요.","按场景整理N3常考单词，方便记忆。")),
 ]),
 (T("文法・JLPT対策","Grammar & JLPT prep","문법・JLPT 대비","语法・JLPT备考"), "N3", [
  dict(t="日本語総まとめ N3 文法［増補改訂版・英語ベトナム語版］", en="Nihongo So-matome N3 Grammar", tags=["N3",T("模擬試験つき","Practice tests","모의시험 포함","附模拟考试")], isbn="9784866395081", u=dp("4866395087"),
       d=T("N3の文法を短い期間でまとめて学べる定番シリーズ。模擬試験も入っています。","A popular series to study N3 grammar in a short time. Includes practice tests.","N3 문법을 짧은 기간에 정리할 수 있는 인기 시리즈. 모의시험도 들어 있어요.","短时间系统学习N3语法的经典系列，附模拟考试。")),
  dict(t="A Dictionary of Basic Japanese Grammar［第2版］", en="日本語基本文法辞典 (2nd Edition)", tags=[T("初級〜","Beginner+","초급〜","初级起"),T("辞書","Dictionary","사전","词典"),TEACH], isbn="9784789019095", u=dp("4789019098"),
       d=T("学習者にも先生にも長く愛されている、英語で読める文法の辞典。2025年に改訂版が出ました。","A long-loved grammar dictionary in English for learners and teachers. Revised in 2025.","학습자와 교사 모두에게 오래 사랑받는 영어 문법 사전. 2025년에 개정판이 나왔어요.","深受学习者和教师喜爱的英文日语语法词典，2025年出版修订版。")),
  dict(t="新完全マスター文法 N3", en="Shin Kanzen Master N3 Grammar", tags=["N3"], q="新完全マスター 文法 N3", u=sr("新完全マスター 文法 N3"),
       d=T("JLPT対策の定番シリーズ。レベルや分野を選んで探せます。","A standard JLPT prep series. Search by level and skill.","JLPT 대비의 대표 시리즈. 레벨과 분야를 골라 찾을 수 있어요.","JLPT备考经典系列，可按级别和科目查找。")),
 ]),
]

HON = [
 (T("多読におすすめの本","Graded readers for extensive reading","다독에 추천하는 책","推荐多读的书"), T("入門〜初級","Beginner","입문〜초급","入门〜初级"), [
  dict(t="レベル別日本語多読ライブラリー レベル1", en="Japanese Graded Readers Level 1", tags=[BEG,AUDIO], isbn="9784866398969", u=dp("4866398965"),
       d=T("日本語のレベルに合わせて、気軽に楽しく読める読みものシリーズ。入門から中級まで5つのレベルがあります。","Easy, fun readers matched to your level. Five levels from beginner to intermediate.","일본어 레벨에 맞춰 가볍고 즐겁게 읽을 수 있는 시리즈. 입문부터 중급까지 5단계가 있어요.","按日语水平分级、轻松愉快阅读的读物系列，从入门到中级共5个级别。")),
  dict(t="にほんご多読ブックス", en="Japanese Graded Readers (Taishukan)", tags=[T("入門〜中級","Beginner–Intermediate","입문〜중급","入门〜中级"),T("セット","Box set","세트","套装")], q="にほんご多読ブックス", u=sr("にほんご多読ブックス"),
       d=T("昔話や日本の文化など、いろいろなお話がレベル別にそろった読みもの。図書館や日本語クラスでもよく使われています。","Folk tales, Japanese culture and more, sorted by level. Often used in libraries and classes.","옛날이야기와 일본 문화 등 다양한 이야기가 레벨별로 모인 읽을거리. 도서관과 일본어 수업에서도 많이 써요.","民间故事、日本文化等各种故事按级别分类的读物，图书馆和日语课上也常用。")),
  dict(t="げんき多読ブックス", en="GENKI Japanese Readers", tags=[BEG], q="げんき多読ブックス", u=sr("げんき多読ブックス"),
       d=T("げんきで習った文法や単語で読める読みもの。教科書のあとに読むのにぴったり。","Readers using the grammar and words from GENKI. Perfect after the textbook.","겐키에서 배운 문법과 단어로 읽을 수 있는 읽을거리. 교과서 다음에 읽기 딱 좋아요.","用GENKI学过的语法和单词就能读懂的读物，学完课本后读正合适。")),
 ]),
 (T("日本の文化を知る本","Books about Japanese culture","일본 문화를 알 수 있는 책","了解日本文化的书"), "", [
  dict(t=T("日本の文化・生活をやさしく紹介する本","Easy books on Japanese culture & life","일본 문화・생활을 쉽게 소개하는 책","简单介绍日本文化和生活的书"), tags=[T("文化","Culture","문화","文化")],
       q="日本文化 紹介 本 やさしい日本語", u=sr("日本文化 紹介 本 やさしい日本語"),
       d=T("日本の行事や生活の習慣など、日本の文化を知りたい人向けの本を探せます。","Find books on Japanese festivals, customs and daily life.","일본의 행사와 생활 습관 등 일본 문화를 알고 싶은 사람을 위한 책을 찾을 수 있어요.","可查找介绍日本节日、生活习惯等日本文化的书。")),
 ]),
 (T("日本語教師のための本","Books for Japanese teachers","일본어 교사를 위한 책","日语教师用书"), "", [
  dict(t="一歩進んだ日本語文法の教え方 1", en="Teaching Japanese Grammar 1 (Kuroshio)", tags=[TEACH,T("文法の教え方","Teaching grammar","문법 지도","语法教学")], isbn="9784874247365", u=dp("4874247369"),
       d=T("学習者がつまずきやすい初級・中級の文法を取り上げて、シンプルで分かりやすい導入のしかたを提案する本。",
           "Takes up beginner and intermediate grammar that learners often struggle with, and suggests simple, clear ways to introduce it.",
           "학습자가 자주 막히는 초급・중급 문법을 다루고, 간단하고 알기 쉬운 도입 방법을 제안하는 책.",
           "针对学习者容易卡住的初中级语法，提出简单易懂的导入方法。")),
  dict(t="みんなの日本語 初級I 第2版 教え方の手引き", en="Minna no Nihongo I Teacher's Guide (2nd Ed.)", tags=[TEACH,T("授業の流れ","Lesson flow","수업 흐름","教学流程")], isbn="9784883197347", u=dp("4883197344"),
       d=T("『みんなの日本語 初級I 第2版』に合わせた先生用の手引き。各課の教え方が授業の流れにそって紹介されています。",
           "The teacher's guide for Minna no Nihongo Elementary I (2nd Ed.), showing how to teach each lesson step by step.",
           "『민나노 니홍고 초급I 제2판』용 교사 지도서. 과마다 수업 흐름에 따라 가르치는 방법이 소개되어 있어요.",
           "配合《大家的日语 初级I 第2版》的教师用指导书，按教学流程介绍各课的教法。")),
  dict(t="日本語教員試験 対策問題集", en="Exam workbook for registered Japanese teachers (ALC)", tags=[TEACH,T("国家試験","National exam","국가시험","国家考试")], isbn="9784757444737", u=dp("4757444737"),
       d=T("国家資格「登録日本語教員」の日本語教員試験に向けた問題集（アルク、2026年9月発売）。",
           "A practice workbook for the national exam to become a registered Japanese teacher (ALC, Sept. 2026).",
           "국가자격 '등록 일본어 교원' 시험 대비 문제집(아루쿠, 2026년 9월 발매).",
           "面向国家资格“注册日语教员”考试的习题集（ALC，2026年9月出版）。")),
  dict(t="新版 図表でスッキリわかる 日本語教員試験合格キーワード1450", en="Key terms for the Japanese teacher exam (Shobunsha)", tags=[TEACH,T("用語集","Glossary","용어집","术语集")], isbn="9784794995568", u=dp("4794995563"),
       d=T("日本語教員試験に必要なキーワードを、図表を使ってコンパクトに解説した用語集（晶文社、2026年6月発売）。",
           "A compact glossary of key terms for the teacher exam, explained with charts (Shobunsha, June 2026).",
           "일본어 교원 시험에 필요한 키워드를 도표로 간결하게 설명한 용어집(쇼분샤, 2026년 6월 발매).",
           "用图表简明解说日语教员考试必备关键词的术语集（晶文社，2026年6月出版）。")),
  dict(t=T("授業で使えるアクティビティの本","Classroom activity books","수업용 액티비티 책","课堂活动用书"), tags=[TEACH,T("授業のアイデア","Lesson ideas","수업 아이디어","上课点子")], q="日本語 授業 アクティビティ アイディア集", u=sr("日本語 授業 アクティビティ アイディア集"),
       d=T("ゲームやペアワークなど、授業ですぐ使える活動のアイデア集を探せます。","Find ready-to-use ideas like games and pair work.","게임과 짝 활동 등 수업에서 바로 쓸 수 있는 활동 아이디어집을 찾을 수 있어요.","可查找游戏、双人练习等课堂马上能用的活动点子集。")),
 ]),
]

base = os.path.dirname(os.path.abspath(__file__))
for slug, title, sub, secs in [
  ("kyozai", T("おすすめの日本語教材","Recommended Japanese Textbooks","추천 일본어 교재","推荐日语教材"),
   T("日本語の先生が、レベル別におすすめの教科書・単語帳・文法書を選びました。","Textbooks, vocabulary and grammar books picked by level by a native Japanese teacher.","일본어 선생님이 레벨별로 추천 교과서・단어장・문법책을 골랐어요.","日语老师按级别精选的教材、单词书和语法书。"), KYOZAI),
  ("hon", T("おすすめの本","Recommended Books","추천 도서","推荐图书"),
   T("日本語学習者のための読みものと、日本語の先生におすすめの本です。","Graded readers for learners and books for Japanese teachers.","일본어 학습자를 위한 읽을거리와 일본어 선생님께 추천하는 책이에요.","面向日语学习者的读物，以及推荐给日语老师的书。"), HON)]:
    os.makedirs(os.path.join(base, slug), exist_ok=True)
    open(os.path.join(base, slug, "index.html"), "w").write(page(slug, title, sub, secs))
print("ok")
