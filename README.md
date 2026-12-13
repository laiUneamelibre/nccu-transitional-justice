# 「政」在轉型中——政大校園及在地白色恐怖推廣計劃

計畫網站（GitHub Pages，純靜態，無需建置）。

## 頁面
- `index.html` 首頁（計畫名稱、英文色塊排版）
- `about.html` 關於計劃（計畫說明、走讀與真人圖書館、走讀站點）
- `people.html` 前輩資訊（受難者分組選單與每位前輩的子頁，網址 `people.html#代號`）
- `resources.html` 相關資料（資料庫、各前輩的參考來源）
- `chen-bang-zhu.html` 陳邦助完整辭條頁

## 內容在哪裡改
網站文字都放在 `data/` 裡，改這三個檔案就會更新網站：
- `data/victims.json` 前輩資料（名字、分組、生卒、狀態、摘要、年表、內文、來源）
- `data/events.json` 走讀與真人圖書館活動、走讀站點
- `data/site.json` 計畫名稱、介紹、首頁按鈕

## 重新產生頁面骨架
`python3 scripts/gen.py`（只有改了選單或頁面結構才需要）。
