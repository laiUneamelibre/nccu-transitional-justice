# Builds the page shells. Content lives in data/*.json (edited in the CMS).
NAV=[("index.html","首頁","Home","home"),("about.html","關於計劃","About","about"),("people.html","前輩資訊","People","people"),("resources.html","相關資料","Archive","resources")]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@500;700&family=Noto+Sans+TC:wght@400;500;700&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">'
def page(file,key,title,search,body,pre=""):
    nav="".join(f'<a href="{pre}{f}"{" aria-current=page" if k==key else ""}><i>0{i}</i>{zh}</a>' for i,(f,zh,en,k) in enumerate(NAV))
    html=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="「政」在轉型中：政大校園及在地白色恐怖推廣計劃。介紹政大教職員、學生與木柵在地的白色恐怖受難前輩，以及走讀、真人圖書館與相關資料。">
<style>:root{{color-scheme:light}}</style>
{FONTS}
<link rel="stylesheet" href="{pre}assets/style.css">
<script>document.documentElement.classList.add('js');setTimeout(()=>document.documentElement.classList.add('ready'),1500)</script>
</head>
<body data-page="{key}">
<header class="top"><a class="brand" href="{pre}index.html">「政」在轉型中</a><nav aria-label="主選單">{nav}</nav></header>
{body}
<footer><span>「政」在轉型中．政大校園及在地白色恐怖推廣計劃．國立政治大學台灣史研究所</span><span>內容為工作初稿，持續核對中</span></footer>
<script src="{pre}assets/app.js"></script>
</body>
</html>
'''
    open(file,'w').write(html)

S="「政」在轉型中是政大校園及在地白色恐怖推廣計劃的網站。以檔案卷宗般的黑白灰銀版面與直排標題，介紹政大教職員、學生與木柵在地的受難前輩，每位前輩一頁辭條，另有計畫介紹、走讀與真人圖書館活動和相關資料。"

page("index.html","home","「政」在轉型中｜政大校園及在地白色恐怖推廣計劃",S,'''<main class="home">
<div class="h-file mono"><span>檔號 NCCU–TJ</span><span>2026.8 — 2027.5</span></div>
<h1 class="h-v" aria-label="「政」在轉型中"><span style="--i:0">「</span><span style="--i:1">政</span><span style="--i:2">」</span><span style="--i:3">在</span><span style="--i:4">轉</span><span style="--i:5">型</span><span style="--i:6">中</span></h1>
<div class="h-body">
<p class="h-sub">政大校園及在地<br>白色恐怖推廣計劃</p>
<p class="h-line">回到政大與木柵，認識在威權時代失去自由的師生與鄰人。</p>
<p class="mono h-en">In Transition — NCCU Campus &amp; Local White Terror Memory Project</p>
<ol class="h-idx">
<li><a href="about.html"><i>壹</i><b>關於計劃</b><span class="mono">About</span><em aria-hidden="true">→</em></a></li>
<li><a href="people.html"><i>貳</i><b>前輩資訊</b><span class="mono">People</span><em aria-hidden="true">→</em></a></li>
<li><a href="resources.html"><i>參</i><b>相關資料</b><span class="mono">Archive</span><em aria-hidden="true">→</em></a></li>
</ol>
</div>
</main>''')

page("about.html","about","關於計劃｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono">01 ／ About</span><h1>關於計劃</h1></header>
<main class="wrap">
<div id="intro"></div>
<div class="mgrid" id="actions" style="margin:10px 0 48px"></div>
<div class="duo">
<section class="panel"><span class="mono">Walks</span><div><h2>走讀</h2><p id="walkintro"></p></div></section>
<section class="panel"><span class="mono">Talks</span><div><h2>真人圖書館</h2><p id="libintro"></p></div></section>
</div>
<div class="chips" id="evfilter" role="group" aria-label="篩選活動" style="margin-top:24px;margin-bottom:0"><button class="chip" type="button" data-t="" aria-pressed="true">全部</button><button class="chip" type="button" data-t="走讀" aria-pressed="false">走讀</button><button class="chip" type="button" data-t="真人圖書館" aria-pressed="false">真人圖書館</button></div>
<div class="evs" id="events" style="margin-top:12px"></div>
<section class="esec"><h3>Route<small>走讀候選地點</small></h3><ol class="stops" id="stops"></ol></section>
<p class="note" id="notice" style="margin-top:36px"></p>
</main>''')

page("people.html","people","前輩資訊｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono">02 ／ People</span><h1>前輩資訊</h1></header>
<button class="menubtn" id="menubtn" type="button" aria-expanded="false" aria-controls="side"><span>全部前輩</span><b>選單 ▾</b></button>
<div class="vlay"><aside class="side" id="side" aria-label="前輩名單"></aside><main class="wrap main" id="main"><p>讀取中…</p></main></div>''')

page("resources.html","resources","相關資料｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono">03 ／ Archive</span><h1>相關資料</h1></header>
<main class="wrap">
<section class="esec" style="margin-top:0"><h3>Databases<small>查詢資料庫</small></h3>
<div class="dbs">
<a class="db" href="https://memory.nhrm.gov.tw/" target="_blank" rel="noopener"><b>國家人權記憶庫</b><span>國家人權博物館的人物、事件、口述與史料</span><span class="arw">↗</span></a>
<a class="db" href="https://aa.archives.gov.tw/" target="_blank" rel="noopener"><b>國家檔案資訊網</b><span>國家發展委員會檔案管理局的政治檔案目錄與影像</span><span class="arw">↗</span></a>
<a class="db" href="https://twtjcdb.nhrm.gov.tw/" target="_blank" rel="noopener"><b>臺灣轉型正義資料庫</b><span>政治案件的判決與受裁判人資料</span><span class="arw">↗</span></a>
<a class="db" href="https://www.nhrm.gov.tw/" target="_blank" rel="noopener"><b>國家人權博物館</b><span>景美、綠島園區與出版品</span><span class="arw">↗</span></a>
</div></section>
<section class="esec"><h3>Entries<small>辭條初稿</small></h3><p><a class="btn" href="chen-bang-zhu.html">陳邦助：辭條初稿與專題分析 <span class="arw">→</span></a></p></section>
<section class="esec"><h3>Sources<small>各前輩的資料來源</small></h3><ul class="res" id="bypeople"></ul></section>
<section class="esec"><h3>More<small>待補充</small></h3><div class="mgrid" id="more"></div></section>
</main>''')


print("ok")
