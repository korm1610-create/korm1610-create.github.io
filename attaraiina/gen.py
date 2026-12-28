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
IMGX = {"9784874245507":"_1_3","9784874245620":"_1_3","9784789018319":"_1_3","9784789018326":"_1_3","9784757442986":"_1_6","9784794608215":"_1_5","9784757444737":"_1_6","9784794995568":"_1_4"}
def cover(i): return f"https://thumbnail.image.rakuten.co.jp/@0_mall/book/cabinet/{i[-4:]}/{i}{IMGX.get(i,'')}.jpg?_ex=240x240"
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


def i10(s):
    c=s[3:12]; t=sum((10-i)*int(d) for i,d in enumerate(c)); r=(11-t%11)%11
    return c+('X' if r==10 else str(r))
def B(t, en, isbn, tags, d):
    return dict(t=t, en=en, isbn=isbn, u=dp(i10(isbn)), tags=tags, d=d)
ENG = T("英語の説明つき","English explanations","영어 설명","附英文说明")
SELF = T("独学OK","Self-study OK","독학 가능","可自学")
DRILL = T("練習問題","Exercises","연습 문제","练习题")
CLASS = T("教室向け","For classrooms","수업용","适合课堂")
AUDIO = T("音声つき","With audio","음성 포함","附音频")
DAY2 = T("1日2ページ","2 pages a day","하루 2쪽","每天2页")
TEACH = T("先生向け","For teachers","교사용","教师用")
BEG = T("初級","Beginner","초급","初级")
CULT = T("文化","Culture","문화","文化")
EXAM = T("試験対策","Exam prep","시험 대비","备考")
IDEA = T("授業のアイデア","Lesson ideas","수업 아이디어","上课点子")

KYOZAI = [
 (T("入門・初級の教科書","Beginner textbooks","입문・초급 교과서","入门・初级教材"), "N5〜N4", [
  B("初級日本語 げんき I［第3版］","GENKI I (3rd Edition)","9784789017305",["N5",ENG,SELF],
    T("世界中の大学や日本語学校で使われている定番の教科書。会話・文法・読み書きをバランスよく学べます。","A classic textbook used worldwide. Learn conversation, grammar, reading and writing in balance.","전 세계에서 쓰는 대표 교과서. 회화・문법・읽기・쓰기를 고르게 배울 수 있어요.","全球广泛使用的经典教材，均衡学习会话、语法、读写。")),
  B("初級日本語 げんき I ワークブック［第3版］","GENKI I Workbook (3rd Edition)","9784789017312",["N5",DRILL],
    T("げんき I の課ごとの練習問題。教科書とセットで使います。","Exercises for each lesson of GENKI I. Use with the textbook.","겐키 I의 과별 연습 문제. 교과서와 함께 써요.","《GENKI I》各课练习题，与课本配套使用。")),
  B("初級日本語 げんき II［第3版］","GENKI II (3rd Edition)","9784789017329",["N4",ENG],
    T("げんき I の続き。初級の文法をひととおり学べます。","The sequel to GENKI I. Covers the rest of beginner grammar.","겐키 I의 다음 권. 초급 문법을 모두 배울 수 있어요.","《GENKI I》续篇，学完全部初级语法。")),
  B("初級日本語 げんき II ワークブック［第3版］","GENKI II Workbook (3rd Edition)","9784789017336",["N4",DRILL],
    T("げんき II の課ごとの練習問題。","Exercises for each lesson of GENKI II.","겐키 II의 과별 연습 문제.","《GENKI II》各课练习题。")),
  B("みんなの日本語 初級I 第2版 本冊","Minna no Nihongo Elementary I (2nd Edition)","9784883196036",["N5",CLASS],
    T("日本の日本語学校で多く使われている教科書。説明は日本語だけなので、翻訳・文法解説と一緒に使うのがおすすめ。","Widely used at schools in Japan. All in Japanese, so use it with the translation & grammar notes.","일본의 일본어 학교에서 많이 쓰는 교과서. 일본어로만 되어 있어서 번역・문법 해설과 함께 쓰는 걸 추천해요.","日本的日语学校常用教材。书中只有日语，建议搭配翻译・语法解说使用。")),
  B("みんなの日本語 初級I 第2版 翻訳・文法解説 英語版","Minna no Nihongo I Translation & Grammar Notes (English)","9784883196043",["N5",ENG],
    T("本冊の単語や文法を英語で確認できる副教材。本冊とセットで。","Check the main text's words and grammar in English. Use with the main text.","본책의 단어와 문법을 영어로 확인하는 부교재. 본책과 함께.","用英语确认课本单词和语法的辅助教材，与课本配套使用。")),
  B("みんなの日本語 初級II 第2版 本冊","Minna no Nihongo Elementary II (2nd Edition)","9784883196463",["N4",CLASS],
    T("初級Iの続き。初級の後半の文法を学べます。","The sequel to Elementary I, covering the second half of beginner grammar.","초급I의 다음 권. 초급 후반 문법을 배워요.","初级I续篇，学习初级后半部分语法。")),
  B("みんなの日本語 初級II 第2版 翻訳・文法解説 英語版","Minna no Nihongo II Translation & Grammar Notes (English)","9784883196647",["N4",ENG],
    T("初級IIの単語や文法を英語で確認できる副教材。","English notes for the words and grammar of Elementary II.","초급II의 단어와 문법을 영어로 확인하는 부교재.","用英语确认初级II单词和语法的辅助教材。")),
  B("できる日本語 初級 本冊【第2版】","Dekiru Nihongo Elementary (2nd Edition)","9784757442658",["N5〜N4",CLASS],
    T("「できること」を目標に、場面の中で話す力をのばす教科書。","A can-do based textbook that builds speaking skills in real situations.","'할 수 있는 것'을 목표로 장면 속에서 말하기 실력을 키우는 교과서.","以“能做到的事”为目标，在场景中提高口语能力的教材。")),
  B("できる日本語 初中級 本冊【第2版】","Dekiru Nihongo Pre-Intermediate (2nd Edition)","9784757442665",["N4〜N3",CLASS],
    T("「できる日本語 初級」の次のステップ。初級から中級へのかけ橋に。","The next step after Dekiru Nihongo Elementary, bridging to intermediate.","'데키루 니혼고 초급' 다음 단계. 초급에서 중급으로 가는 다리.","《Dekiru Nihongo 初级》的下一步，连接初级和中级。")),
  B("まるごと 日本のことばと文化 入門 A1 りかい","Marugoto Starter A1 (Rikai)","9784384057539",["A1",CULT],
    T("国際交流基金の教科書。ことばの知識と日本の文化をいっしょに学べます。","By the Japan Foundation. Learn language knowledge together with Japanese culture.","국제교류기금의 교과서. 언어 지식과 일본 문화를 함께 배울 수 있어요.","国际交流基金编写，语言知识与日本文化一起学。")),
  B("まるごと 日本のことばと文化 入門 A1 かつどう","Marugoto Starter A1 (Katsudoo)","9784384057522",["A1",CLASS],
    T("「まるごと」の会話・活動編。話す・聞くを中心に練習できます。","The activity book of Marugoto, focused on speaking and listening.","'마루고토'의 회화・활동편. 말하기・듣기 중심으로 연습해요.","《Marugoto》会话・活动篇，以听说练习为主。")),
  B("まるごと 日本のことばと文化 初級1 A2 りかい","Marugoto Elementary 1 A2 (Rikai)","9784384057553",["A2",CULT],
    T("まるごと入門の次のレベル。ことばの知識と文化をいっしょに。","The level after Marugoto Starter. Language knowledge plus culture.","마루고토 입문 다음 레벨. 언어 지식과 문화를 함께.","Marugoto入门的下一级，语言知识与文化一起学。")),
  B("まるごと 日本のことばと文化 初級1 A2 かつどう","Marugoto Elementary 1 A2 (Katsudoo)","9784384057546",["A2",CLASS],
    T("初級1の会話・活動編。","The activity book for Marugoto Elementary 1.","초급1의 회화・활동편.","初级1的会话・活动篇。")),
  B("NEJ: A New Approach to Elementary Japanese 1","テーマで学ぶ基礎日本語 1","9784874245507",["N5",ENG],
    T("登場人物の話を通して、テーマごとに日本語を学べる教科書。","Learn Japanese by theme through the stories of its characters.","등장인물의 이야기를 통해 주제별로 일본어를 배우는 교과서.","通过登场人物的故事，按主题学习日语的教材。")),
  B("NEJ: A New Approach to Elementary Japanese 2","テーマで学ぶ基礎日本語 2","9784874245620",["N4",ENG],
    T("NEJ 1 の続き。","The sequel to NEJ 1.","NEJ 1의 다음 권.","NEJ 1的续篇。")),
 ]),
 (T("漢字・単語","Kanji & vocabulary","한자・단어","汉字・单词"), "N5〜N3", [
  B("KANJI LOOK AND LEARN","512 Kanji with Illustrations","9784789013499",["N5〜N3",T("イラストで覚える","Learn with pictures","그림으로 외우기","看图记忆")],
    T("イラストとストーリーで漢字の形と意味を覚えられる、げんきシリーズの漢字教材。","A GENKI-series kanji book. Remember kanji with pictures and stories.","그림과 이야기로 한자를 외우는 겐키 시리즈 한자 교재.","GENKI系列汉字教材，借助插图和故事记汉字。")),
  B("基本漢字500 VOL.1［新版第2版］","Basic Kanji Book Vol.1","9784893589736",["N5〜N4",SELF],
    T("基本の漢字を、読み・書き・使い方まで少しずつ学べる定番の漢字教材。","A standard kanji book for learning readings, writing and usage step by step.","기본 한자를 읽기・쓰기・쓰임까지 조금씩 배우는 대표 한자 교재.","循序渐进学习基础汉字读写和用法的经典教材。")),
  B("はじめての日本語能力試験 N5単語1000","1000 Essential Vocabulary for the JLPT N5","9784872179811",["N5",AUDIO],
    T("テーマごとに単語を覚えられる単語帳。例文の音声つき。","A vocabulary book by theme, with example-sentence audio.","주제별로 단어를 외우는 단어장. 예문 음성 포함.","按主题记单词，附例句音频。")),
  B("はじめての日本語能力試験 N4単語1500","1500 Essential Vocabulary for the JLPT N4","9784872179828",["N4",AUDIO],
    T("N5単語1000の次のレベル。N4によく出る単語をテーマごとに。","The next step after N5. Common N4 words by theme.","N5 다음 단계. N4에 자주 나오는 단어를 주제별로.","N5的下一级，按主题收录N4常考单词。")),
  B("はじめての日本語能力試験 N3単語2000","2000 Essential Vocabulary for the JLPT N3","9784872179835",["N3",AUDIO],
    T("N3によく出る単語2000語。赤シートつきでくり返し練習できます。","2,000 common N3 words, with a red sheet for repeated practice.","N3에 자주 나오는 단어 2000개. 빨간 시트로 반복 연습해요.","2000个N3常考单词，附红色遮挡板反复练习。")),
  B("日本語総まとめ N3 漢字［増補改訂版］","Nihongo So-matome N3 Kanji","9784866394961",["N3",DAY2],
    T("1日2ページで、少しずつN3の漢字を学べます。","Learn N3 kanji two pages a day.","하루 2쪽씩 N3 한자를 배워요.","每天2页学习N3汉字。")),
  B("日本語総まとめ N3 語彙［増補改訂版］","Nihongo So-matome N3 Vocabulary","9784866395029",["N3",DAY2],
    T("N3によく出る単語を、場面ごとにまとめて覚えられます。","Common N3 words grouped by situation.","N3 단어를 장면별로 정리해서 외워요.","按场景整理N3常考单词。")),
  B("改訂版 新完全マスター単語 N3 重要1800語","Shin Kanzen Master N3 Vocabulary 1800","9784883198870",["N3",EXAM],
    T("N3の重要単語1800語を、使い方といっしょに覚えられます。","1,800 key N3 words learned with their usage.","N3 중요 단어 1800개를 쓰임과 함께 외워요.","连同用法记忆1800个N3重点单词。")),
 ]),
 (T("文法・JLPT対策","Grammar & JLPT prep","문법・JLPT 대비","语法・JLPT备考"), "N3", [
  B("日本語総まとめ N3 文法［増補改訂版］","Nihongo So-matome N3 Grammar","9784866395081",["N3",EXAM],
    T("N3の文法を短い期間でまとめて学べる定番シリーズ。","A popular series for studying N3 grammar quickly.","N3 문법을 짧게 정리하는 인기 시리즈.","短期系统学习N3语法的经典系列。")),
  B("新完全マスター文法 日本語能力試験N3","Shin Kanzen Master N3 Grammar","9784883196104",["N3",EXAM],
    T("JLPT対策の定番シリーズ。文法をしっかり固めたい人に。","A standard JLPT series for building solid grammar.","JLPT 대비 대표 시리즈. 문법을 탄탄히 하고 싶은 사람에게.","JLPT备考经典系列，适合想打牢语法的人。")),
  B("新完全マスター読解 日本語能力試験N3","Shin Kanzen Master N3 Reading","9784883196715",["N3",EXAM],
    T("N3の読解問題に慣れるための問題集。","A workbook to get used to N3 reading questions.","N3 독해 문제에 익숙해지기 위한 문제집.","熟悉N3阅读题的习题集。")),
  B("TRY！日本語能力試験N3［改訂版］","TRY! JLPT N3 (Revised)","9784866396668",["N3",AUDIO],
    T("文法を、会話や文章の中で使いながら身につけられる問題集。","Learn grammar by using it in conversations and texts.","문법을 회화와 글 속에서 쓰면서 익히는 문제집.","在会话和文章中运用语法、加以掌握的习题集。")),
 ]),
 (T("中級の教科書","Intermediate textbooks","중급 교과서","中级教材"), "N3〜N2", [
  B("4技能でひろがる 中級日本語カルテット I","QUARTET: Intermediate Japanese I","9784789016957",["N3",ENG],
    T("初級が終わった人のための中級総合教材。読む・書く・話す・聞くの4技能をN3レベルからバランスよく伸ばせます。","A comprehensive intermediate textbook for those who finished beginner level. Build reading, writing, speaking and listening together from N3.","초급을 마친 사람을 위한 중급 종합 교재. 읽기・쓰기・말하기・듣기 4가지 능력을 N3 레벨부터 균형 있게 키울 수 있어요.","适合初级毕业者的中级综合教材。从N3水平开始均衡提高读写听说四项技能。")),
  B("中級日本語 とびら I","TOBIRA I: Intermediate Japanese","9784801110182",["N3〜N2",ENG],
    T("ロングセラーの中級日本語教材「とびら」の前半（中級前半）。日本の地理・文化などのテーマで読む・話す力を伸ばします。","The first half of the long-selling textbook Tobira. Build reading and speaking skills through themes on Japanese geography and culture.","스테디셀러 중급 교재 '토비라'의 전반부(중급 전반). 일본의 지리・문화 등 주제로 읽기・말하기 실력을 키워요.","畅销中级教材《Tobira》的前半部分（中级前半）。通过日本地理、文化等主题提升读写口语能力。")),
  B("TRY！日本語能力試験N2［改訂版］","TRY! JLPT N2 (Revised)","9784872179033",["N2",AUDIO],
    T("会話や文章の中で文法を使いながら身につけられる、N2対策の定番問題集。","A standard N2 prep workbook that builds grammar through conversations and texts.","회화와 글 속에서 문법을 쓰면서 익히는 N2 대비 대표 문제집.","在会话和文章中运用语法、加以掌握的N2备考经典习题集。")),
  B("日本語総まとめ N2 文法［増補改訂版］","Nihongo So-matome N2 Grammar","9784866395067",["N2",DAY2],
    T("1日2ページで、N2の文法を少しずつ学べる定番シリーズ。","Learn N2 grammar two pages a day with this popular series.","하루 2쪽씩 N2 문법을 조금씩 배우는 인기 시리즈.","每天2页，循序渐进学习N2语法的热门系列。")),
  B("日本語総まとめ N2 語彙［増補改訂版］","Nihongo So-matome N2 Vocabulary","9784866395005",["N2",DAY2],
    T("N2によく出る単語を、場面ごとにまとめて覚えられます。","Common N2 words grouped by situation.","N2에 자주 나오는 단어를 장면별로 정리해서 외워요.","按场景整理N2常考单词。")),
  B("新完全マスター文法 日本語能力試験N2","Shin Kanzen Master N2 Grammar","9784883195657",["N2",EXAM],
    T("N2の重要文法形式をしっかり学べる、JLPT対策の定番シリーズ。","A standard JLPT series for mastering key N2 grammar patterns.","N2 중요 문법 형식을 탄탄히 배우는 JLPT 대비 대표 시리즈.","系统学习N2重点语法的JLPT备考经典系列。")),
 ]),
 (T("上級の教科書","Advanced textbooks","고급 교과서","高级教材"), "N2〜N1", [
  B("上級へのとびら コンテンツとマルチメディアで学ぶ日本語","TOBIRA: Gateway to Advanced Japanese","9784874244470",["N2〜N1",CLASS],
    T("中級から上級への橋渡しとなる、ロングセラーの総合教材。日本や日本人についての幅広い知識を、読む・書く・話す・聞くを通して深めます。","A long-selling textbook bridging intermediate to advanced. Deepen knowledge about Japan through reading, writing, speaking and listening.","중급에서 상급으로 이어주는 스테디셀러 종합 교재. 일본에 대한 폭넓은 지식을 읽기・쓰기・말하기・듣기로 깊이 있게 배워요.","连接中级与高级的畅销综合教材。通过读写听说深入了解日本的方方面面。")),
  B("TRY！日本語能力試験N1","TRY! JLPT N1","9784872179040",["N1",AUDIO],
    T("新聞記事やビジネス会話など、実用的な文章を通してN1の文法を学べる問題集。","Learn N1 grammar through practical texts like newspaper articles and business conversations.","신문 기사와 비즈니스 회화 등 실용적인 글을 통해 N1 문법을 배우는 문제집.","通过报纸文章、商务会话等实用文章学习N1语法的习题集。")),
  B("日本語総まとめ N1 漢字［増補改訂版］","Nihongo So-matome N1 Kanji","9784866395104",["N1",DAY2],
    T("N1の漢字を、1日2ページで少しずつ学べます。","Learn N1 kanji two pages a day.","N1 한자를 하루 2쪽씩 조금씩 배워요.","每天2页，循序渐进学习N1汉字。")),
  B("新完全マスター文法 日本語能力試験N1","Shin Kanzen Master N1 Grammar","9784883195640",["N1",EXAM],
    T("N1の文法を、充実した解説と練習問題でしっかり固められる定番シリーズ。","A standard series for solidifying N1 grammar with thorough explanations and practice.","N1 문법을 충실한 해설과 연습 문제로 탄탄히 다지는 대표 시리즈.","通过详尽讲解和练习题打牢N1语法的经典系列。")),
 ]),
]

HON = [
 (T("多読におすすめの本","Graded readers for extensive reading","다독에 추천하는 책","推荐多读的书"), T("入門〜中級","Beginner–Intermediate","입문〜중급","入门〜中级"), [
  B("レベル別日本語多読ライブラリー レベル0 vol.1","Japanese Graded Readers Level 0 Vol.1","9784866398020",[T("入門","Starter","입문","入门"),AUDIO],
    T("いちばんやさしいレベル。絵を見ながら、日本語だけで読めます。","The easiest level. Read in Japanese only, with the help of pictures.","가장 쉬운 레벨. 그림을 보면서 일본어로만 읽을 수 있어요.","最简单的级别，看着图就能用日语读懂。")),
  B("レベル別日本語多読ライブラリー レベル1","Japanese Graded Readers Level 1","9784866398969",[BEG,AUDIO],
    T("レベルに合わせて、気軽に楽しく読める読みものシリーズ。","Fun readers matched to your level.","레벨에 맞춰 즐겁게 읽는 시리즈.","按水平分级、轻松阅读的系列。")),
  B("にほんご多読ブックス vol.1","Taishukan Japanese Readers Vol.1","9784469222494",[T("レベル0〜2","Levels 0–2","레벨 0〜2","0〜2级")],
    T("昔話や日本の文化など、いろいろなお話がレベル別にそろった読みもの。","Folk tales, culture and more, sorted by level.","옛날이야기, 문화 등 다양한 이야기가 레벨별로 모인 책.","民间故事、文化等按级别分类的读物。")),
  B("にほんご多読ブックス vol.2","Taishukan Japanese Readers Vol.2","9784469222500",[T("レベル2","Level 2","레벨 2","2级")],
    T("vol.1 の次に。少し長いお話も楽しめます。","After Vol.1. Enjoy slightly longer stories.","vol.1 다음에. 조금 긴 이야기도 즐길 수 있어요.","读完vol.1后接着读，可享受稍长的故事。")),
  B("げんき多読ブックス［Box 1］","GENKI Japanese Readers Box 1","9784789018319",[BEG],
    T("げんきで習った文法や単語で読める読みもの。","Readers using grammar and words from GENKI.","겐키에서 배운 문법과 단어로 읽는 책.","用GENKI学过的语法和单词就能读。")),
  B("げんき多読ブックス［Box 2］","GENKI Japanese Readers Box 2","9784789018326",[BEG],
    T("Box 1 の続き。教科書のあとに読むのにぴったり。","The next box. Perfect after the textbook.","Box 1 다음. 교과서 다음에 읽기 좋아요.","Box 1续篇，学完课本后读正合适。")),
 ]),
 (T("日本文化","Japanese culture","일본 문화","日本文化"), "", [
  B("日本人の心がわかる日本語［改訂新版］","Understanding the Japanese Mind through Words","9784866393773",[CULT],
    T("日本語の表現から、日本人の考え方や気持ちを知ることができる本。","Learn how Japanese people think and feel through everyday expressions.","일본어 표현을 통해 일본인의 생각과 마음을 알 수 있는 책.","通过日语表达了解日本人的想法和心情。")),
  B("増補改訂版 英語で日本紹介ハンドブック","Handbook for Introducing Japan in English","9784757442986",[CULT,"English"],
    T("日本の文化や習慣を、英語で紹介するためのハンドブック。","A handbook for explaining Japanese culture and customs in English.","일본 문화와 습관을 영어로 소개하는 핸드북.","用英语介绍日本文化和习俗的手册。")),
  B("英語日本紹介事典 JAPAPEDIA［新版］","JAPAPEDIA: Japan in English","9784794608215",[CULT,"English"],
    T("日本のいろいろなことを、日本語と英語で紹介する事典。","An encyclopedia introducing many aspects of Japan in Japanese and English.","일본의 여러 가지를 일본어와 영어로 소개하는 사전.","用日英双语介绍日本方方面面的事典。")),
 ]),
 (T("多文化コミュニケーション","Intercultural communication","다문화 커뮤니케이션","多元文化交流"), "", [
  B("日本語教師のための異文化理解とコミュニケーションスキル","Intercultural Understanding for Japanese Teachers","9784384055726",[TEACH,T("異文化理解","Intercultural","이문화 이해","跨文化理解")],
    T("いろいろな国の学習者と向き合う先生のための、異文化理解とコミュニケーションの本。","On intercultural understanding and communication for teachers of learners from many countries.","여러 나라 학습자를 만나는 교사를 위한 이문화 이해와 커뮤니케이션 책.","面向各国学习者的教师用跨文化理解与沟通读本。")),
  B("改訂版 多文化共生のコミュニケーション","Communication in a Multicultural Society","9784757436084",[T("多文化共生","Multicultural","다문화 공생","多元共生")],
    T("ちがう文化の人どうしが、ともに生きるためのコミュニケーションを考える本。","How people from different cultures can communicate and live together.","다른 문화의 사람들이 함께 살아가기 위한 커뮤니케이션을 생각하는 책.","思考不同文化背景的人如何沟通、共同生活的书。")),
  B("多文化共生の地域日本語教室をめざして","Toward Multicultural Community Japanese Classes","9784775402504",[TEACH,T("地域の教室","Community classes","지역 교실","社区教室")],
    T("地域の日本語教室を、みんなの居場所にするための考え方と教材。","Ideas and materials for making community Japanese classes a place for everyone.","지역 일본어 교실을 모두의 자리로 만들기 위한 생각과 교재.","把社区日语教室打造成大家的归属之所的理念与教材。")),
  B("入門・やさしい日本語［増補版］","Introduction to Easy Japanese","9784866396743",[T("やさしい日本語","Easy Japanese","쉬운 일본어","简明日语")],
    T("外国の人に伝わる「やさしい日本語」の話し方を学べる本。","Learn how to speak \"easy Japanese\" that people from abroad can understand.","외국인에게 잘 전해지는 '쉬운 일본어' 말하기를 배우는 책.","学习外国人也能听懂的“简明日语”说法。")),
 ]),
 (T("日本語教師のための本","Books for Japanese teachers","일본어 교사를 위한 책","日语教师用书"), "", [
  B("いちばんやさしい日本語教育入門","The Easiest Intro to Teaching Japanese","9784866391915",[TEACH,T("入門","Intro","입문","入门")],
    T("これから日本語を教える人やボランティアの人のための入門書。","An introduction for new teachers and volunteers.","이제 일본어를 가르치려는 사람과 자원봉사자를 위한 입문서.","面向新手教师和志愿者的入门书。")),
  B("一歩進んだ日本語文法の教え方 1","Teaching Japanese Grammar 1","9784874247365",[TEACH,T("文法の教え方","Teaching grammar","문법 지도","语法教学")],
    T("学習者がつまずきやすい文法の、シンプルな導入のしかたを提案する本。","Simple ways to introduce grammar points learners often struggle with.","학습자가 막히기 쉬운 문법의 간단한 도입 방법을 제안하는 책.","针对难点语法，提出简单的导入方法。")),
  B("みんなの日本語 初級I 第2版 教え方の手引き","Minna no Nihongo I Teacher's Guide","9784883197347",[TEACH,T("授業の流れ","Lesson flow","수업 흐름","教学流程")],
    T("各課の教え方が、授業の流れにそって紹介されている先生用の手引き。","A teacher's guide showing how to teach each lesson step by step.","과마다 수업 흐름에 따라 가르치는 법을 소개한 교사용 지도서.","按教学流程介绍各课教法的教师指导书。")),
  B("イラスト満載！日本語教師のための活動アイディアブック","Activity Idea Book for Japanese Teachers","9784883197187",[TEACH,IDEA],
    T("楽しくてわかりやすい授業のための、活動のアイデアがたくさん。","Lots of activity ideas for fun, clear lessons.","즐겁고 알기 쉬운 수업을 위한 활동 아이디어가 가득.","大量让课堂有趣易懂的活动点子。")),
  B("やり取り・発表の力を伸ばす 日本語活動アイディア集","Activity Ideas for Interaction & Presentation","9784866397191",[TEACH,IDEA],
    T("やり取りや発表の力をのばす、授業で使える活動のアイデア集。","Classroom activity ideas to build interaction and presentation skills.","주고받기와 발표 실력을 키우는 수업 활동 아이디어집.","提升互动与发表能力的课堂活动点子集。")),
  B("日本語教師のための入門言語学","Intro Linguistics for Japanese Teachers","9784883197392",[TEACH,T("言語学","Linguistics","언어학","语言学")],
    T("日本語を教えるために知っておきたい言語学を、演習で学べる本。","Learn the linguistics Japanese teachers need, through exercises.","일본어를 가르치기 위해 알아야 할 언어학을 연습으로 배우는 책.","通过练习学习日语教师需要的语言学知识。")),
  B("日本語教員試験 対策問題集","Japanese Teacher Exam Workbook (ALC)","9784757444737",[TEACH,EXAM],
    T("国家資格「登録日本語教員」の試験に向けた問題集（2026年9月発売）。","A workbook for the registered Japanese teacher exam (Sept. 2026).","'등록 일본어 교원' 시험 대비 문제집(2026년 9월 발매).","“注册日语教员”考试习题集（2026年9月出版）。")),
  B("新版 図表でスッキリわかる 日本語教員試験合格キーワード1450","Key Terms for the Japanese Teacher Exam","9784794995568",[TEACH,EXAM],
    T("試験に必要なキーワードを、図表でわかりやすくまとめた用語集。","A glossary of exam key terms, explained with charts.","시험에 필요한 키워드를 도표로 정리한 용어집.","用图表整理考试关键词的术语集。")),
  B("日本語教育能力検定試験 完全攻略ガイド 第5版","Japanese Teaching Competency Test Guide (5th Ed.)","9784798167190",[TEACH,EXAM],
    T("日本語教育能力検定試験の範囲を広くカバーした対策テキスト。","A study guide covering the Japanese Language Teaching Competency Test.","일본어 교육 능력 검정시험 범위를 폭넓게 다룬 대비 교재.","全面覆盖日语教育能力检定考试范围的备考教材。")),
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
