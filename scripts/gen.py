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
<footer><span data-t="footer_1">「政」在轉型中．政大校園及在地白色恐怖推廣計劃．國立政治大學台灣史研究所</span><span data-t="footer_2">內容為工作初稿，持續核對中</span></footer>
<script src="{pre}assets/app.js"></script>
</body>
</html>
'''
    open(file,'w').write(html)

S="「政」在轉型中是政大校園及在地白色恐怖推廣計劃的網站。以檔案卷宗般的黑白灰銀版面與直排標題，介紹政大教職員、學生與木柵在地的受難前輩，每位前輩一頁辭條，另有計畫介紹、走讀與真人圖書館活動和相關資料。"

page("index.html","home","「政」在轉型中｜政大校園及在地白色恐怖推廣計劃",S,'''<main class="home">
<div class="h-file mono"><span data-t="file_no">檔號 NCCU–TJ</span><span data-t="period_label">2026.8 — 2027.5</span></div>
<h1 class="h-v" data-t="home_title" aria-label="「政」在轉型中"><span style="--i:0">「</span><span style="--i:1">政</span><span style="--i:2">」</span><span style="--i:3">在</span><span style="--i:4">轉</span><span style="--i:5">型</span><span style="--i:6">中</span></h1>
<div class="h-body">
<p class="h-sub" data-t="home_sub">政大校園及在地<br>白色恐怖推廣計劃</p>
<p class="h-line">回到政大與木柵，認識在威權時代失去自由的師生與鄰人。</p>
<p class="mono h-en" data-t="home_en">In Transition — NCCU Campus &amp; Local White Terror Memory Project</p>
<ol class="h-idx">
<li><a href="about.html"><i>壹</i><b>關於計劃</b><span class="mono">About</span><em aria-hidden="true">→</em></a></li>
<li><a href="people.html"><i>貳</i><b>前輩資訊</b><span class="mono">People</span><em aria-hidden="true">→</em></a></li>
<li><a href="resources.html"><i>參</i><b>相關資料</b><span class="mono">Archive</span><em aria-hidden="true">→</em></a></li>
</ol>
</div>
</main>''')

page("about.html","about","關於計劃｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono" data-t="about_en">01 ／ About</span><h1 data-t="about_title">關於計劃</h1></header>
<main class="wrap about">
<div id="intro"></div>
<section class="esec"><h3>計畫內容<small>What we do</small></h3><ol class="plan" id="plan"></ol></section>
<p class="note" id="notice"></p>
</main>''')

page("people.html","people","前輩資訊｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono" data-t="people_en">02 ／ People</span><h1 data-t="people_title">前輩資訊</h1></header>
<button class="menubtn" id="menubtn" type="button" aria-expanded="false" aria-controls="side"><span>全部前輩</span><b>選單 ▾</b></button>
<div class="vlay"><aside class="side" id="side" aria-label="前輩名單"></aside><main class="wrap main" id="main"><p>讀取中…</p></main></div>''')

page("resources.html","resources","相關資料｜「政」在轉型中",S,'''<header class="pagehead"><span class="mono" data-t="resources_en">03 ／ Archive</span><h1 data-t="resources_title">相關資料</h1></header>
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
