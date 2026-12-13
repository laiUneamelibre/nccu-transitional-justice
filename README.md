# 「政」在轉型中——政大校園及在地白色恐怖推廣計劃

計畫網站（GitHub Pages，純靜態，無需建置）。

## 頁面
- `index.html` 首頁（計畫名稱、英文色塊排版）
- `about.html` 關於計劃（計畫說明、走讀與真人圖書館、走讀站點）
- `people.html` 前輩資訊（受難者分組選單與每位前輩的子頁，網址 `people.html#代號`）
- `resources.html` 相關資料（資料庫、各前輩的參考來源）
- `chen-bang-zhu.html` 陳邦助完整辭條頁
- `admin/` 後台說明

## 內容在哪裡改
網站文字都放在 `data/` 裡，改這三個檔案就會更新網站：
- `data/victims.json` 前輩資料（名字、分組、生卒、狀態、摘要、年表、內文、來源）
- `data/events.json` 走讀與真人圖書館活動、走讀站點
- `data/site.json` 計畫名稱、介紹、首頁按鈕

## 後台（Pages CMS，免費）
1. 打開 https://app.pagescms.org ，用 GitHub 登入。
2. 依畫面安裝 Pages CMS 的 GitHub App，選這個 repo。
3. 左側會出現「前輩資訊」「走讀與講座」「網站設定」三個表單，改完按儲存，網站約一分鐘後更新。
設定檔是 `.pages.yml`。

## 追蹤
- 瀏覽人數：repo 的 Insights → Traffic（只有擁有者看得到，保留 14 天）。
- 修改紀錄：repo 的 Commits。

## 重新產生頁面骨架
`python3 scripts/gen.py`（只有改了選單或頁面結構才需要）。
