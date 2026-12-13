# Builds the page shells. Content lives in data/*.json (edited in the CMS).
NAV=[("index.html","首頁","Home","home"),("about.html","關於計劃","About","about"),("people.html","前輩資訊","People","people"),("resources.html","相關資料","Archive","resources")]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,700..900&family=Noto+Serif+TC:wght@900&family=Noto+Sans+TC:wght@400;500;700&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">'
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
<footer><span>「政」在轉型中．政大校園及在地白色恐怖推廣計劃．國立政治大學台灣史研究所</span><span>內容為工作初稿，持續核對中．<a href="{pre}admin/">後台</a></span></footer>
<script src="{pre}assets/app.js"></script>
</body>
</html>
'''
    open(file,'w').write(html)

S="「政」在轉型中是政大校園及在地白色恐怖推廣計劃的網站。用大塊的紅、黑、灰色塊與壓縮英文字排版，介紹政大教職員、學生與木柵在地的受難前輩，每位前輩一頁辭條，另有計畫介紹、走讀與真人圖書館活動和相關資料。"

page("index.html","home","「政」在轉型中｜政大校園及在地白色恐怖推廣計劃",S,'''<main class="home">
<section class="blk b-acc h-title"><span class="mono">NCCU 1927—2027</span><h1 class="en rise" aria-label="In Transition"><span>In</span><span>Transition</span></h1></section>
<div class="blk b-ink h-zheng" aria-hidden="true"><span class="q q1">「</span><b>政</b><span class="q q2">」</span></div>
<section class="blk b-paper h-zh"><h1>「政」在轉型中</h1><p>政大校園及在地白色恐怖推廣計劃<br>回到政大與木柵，認識在威權時代失去自由的師生與鄰人。</p></section>
<div class="blk b-sand h-sub"><span class="mono">Campus &amp; Local</span><span class="en">White Terror<br>Memory Project</span></div>
<div class="blk b-grey h-year"><span class="mono">Project period</span><span class="en">2026<br>—27</span></div>
<a class="blk tile t1" href="about.html"><span class="num">01</span><div class="row"><div><span class="en">About</span><div class="zh">關於計劃</div></div><span class="arw">→</span></div></a>
<a class="blk tile t2" href="people.html"><span class="num">02</span><div class="row"><div><span class="en">People</span><div class="zh">前輩資訊</div></div><span class="arw">→</span></div></a>
<a class="blk tile t3" href="resources.html"><span class="num">03</span><div class="row"><div><span class="en">Archive</span><div class="zh">相關資料</div></div><span class="arw">→</span></div></a>
</main>''')

page("about.html","about","關於計劃｜「政」在轉型中",S,'''<header class="pagehead"><h1 class="en">About</h1><span class="zh">關於計劃</span></header>
<main class="wrap">
<div id="intro"></div>
<div class="mgrid" id="actions" style="margin:10px 0 48px"></div>
<div class="duo">
<section class="blk b-acc"><span class="en">Walks</span><div><h2 style="font-size:24px;margin-bottom:8px">走讀</h2><p id="walkintro"></p></div></section>
<section class="blk b-ink"><span class="en">Talks</span><div><h2 style="font-size:24px;margin-bottom:8px">真人圖書館</h2><p id="libintro"></p></div></section>
</div>
<div class="chips" id="evfilter" role="group" aria-label="篩選活動" style="margin-top:24px;margin-bottom:0"><button class="chip" type="button" data-t="" aria-pressed="true">全部</button><button class="chip" type="button" data-t="走讀" aria-pressed="false">走讀</button><button class="chip" type="button" data-t="真人圖書館" aria-pressed="false">真人圖書館</button></div>
<div class="evs" id="events" style="margin-top:12px"></div>
<section class="esec"><h3>Route<small>走讀候選地點</small></h3><ol class="stops" id="stops"></ol></section>
<p class="note" id="notice" style="margin-top:36px"></p>
</main>''')

page("people.html","people","前輩資訊｜「政」在轉型中",S,'''<header class="pagehead"><h1 class="en">People</h1><span class="zh">前輩資訊</span></header>
<button class="menubtn" id="menubtn" type="button" aria-expanded="false" aria-controls="side"><span>全部前輩</span><b>選單 ▾</b></button>
<div class="vlay"><aside class="side" id="side" aria-label="前輩名單"></aside><main class="wrap main" id="main"><p>讀取中…</p></main></div>''')

page("resources.html","resources","相關資料｜「政」在轉型中",S,'''<header class="pagehead"><h1 class="en">Archive</h1><span class="zh">相關資料</span></header>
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

page("admin/index.html","admin","後台｜「政」在轉型中","這是「政」在轉型中網站的後台說明頁，說明如何用線上編輯器修改前輩辭條、活動與計畫文字，以及如何查看網站瀏覽次數與修改紀錄。",'''<header class="pagehead"><h1 class="en">Admin</h1><span class="zh">後台</span></header>
<main class="wrap"><div class="body">
<p class="lead">網站的文字都存在三個資料檔裡。用下面的線上編輯器修改、按儲存，約一分鐘後網站就會更新。</p>
<section class="esec" style="margin-top:0"><h3>Edit<small>修改內容</small></h3>
<ol class="stops">
<li><div><b>打開編輯器</b><p>到 Pages CMS，用 GitHub 帳號登入。第一次使用時，依畫面把 Pages CMS 的 GitHub App 安裝到 nccu-transitional-justice 這個專案。</p><a class="btn acc" href="https://app.pagescms.org/" target="_blank" rel="noopener">開啟 Pages CMS <span class="arw">↗</span></a></div></li>
<li><div><b>選要改的內容</b><p>左側會出現「前輩資訊」「關於計劃與活動」「網站文字」三項。前輩資訊裡每位前輩是一筆，可以新增、刪除、調整順序。</p></div></li>
<li><div><b>儲存</b><p>按 Save 會直接更新公開網站，等一分鐘後重新整理即可看到。改錯了可以在 GitHub 的修改紀錄裡找回舊版本。</p></div></li>
</ol></section>
<section class="esec"><h3>Track<small>追蹤使用</small></h3>
<p><a class="btn" href="https://github.com/laiUneamelibre/nccu-transitional-justice/graphs/traffic" target="_blank" rel="noopener">瀏覽次數與來源（近 14 天） <span class="arw">↗</span></a></p>
<p><a class="btn" href="https://github.com/laiUneamelibre/nccu-transitional-justice/commits/main" target="_blank" rel="noopener">每一次修改的紀錄 <span class="arw">↗</span></a></p>
<p class="note">這兩頁只有專案擁有者登入 GitHub 後看得到。</p>
</section>
</div></main>''',pre="../")
print("ok")
