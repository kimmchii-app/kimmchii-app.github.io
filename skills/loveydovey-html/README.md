# 卿卿我我 HTML（loveydovey-html）

![三支手機畫面：深夜電台主持人的角色頁、星塔守門人的海報、夜間古書店店主的角色頁](docs/hero.webp)

給 Claude 用的 skill。請 Claude 寫要貼進「卿卿我我」（LoveyDovey）App 的角色頁 HTML 時，它會照實際貼進 App 測出來的規則寫，避開會被 App 拿掉的寫法，寫完再用附的腳本檢查一遍。

圖中的角色都是測試用的虛構範例，照片是佔位圖。

## 什麼時候用

- 把角色介紹、設定或故事做成能貼進 App 的單頁 HTML。
- 把現成的網頁或海報搬進 App。原本靠 JavaScript 的按鈕、分頁，會改寫成 App 裡點得動的寫法。
- 貼進 App 後跑版：樣式整個不見、動畫不動、按鈕點了沒反應。
- 檔案超過 50,000 字元貼不進去，需要縮減。

## 安裝

**Claude Code**：把 `loveydovey-html` 整個資料夾放進 `~/.claude/skills/`（Windows 是 `C:\Users\使用者名稱\.claude\skills\`）。重開 Claude Code 後，提到卿卿我我的 HTML 就會自動套用，也可以輸入 `/loveydovey-html` 直接叫用。

**Claude 網頁版、桌面 App**：下載打包好的 [loveydovey-html.skill](../loveydovey-html.skill)，到 Claude 設定裡管理 Skills 的地方上傳。如果上傳畫面只接受 .zip，把副檔名改成 .zip 再上傳。

## 怎麼用

不用特別下指令，用平常的話說需求就好，例如：

- 「幫我把這份角色設定做成卿卿我我的 HTML，三個章節用分頁切換。」
- 「這段 HTML 貼進卿卿我我之後樣式全不見了，幫我看哪裡有問題。」
- 「這張海報用 JavaScript 切換分頁，幫我改成能貼進 App 的版本。」
- 「檔案超過 5 萬字，幫我縮到貼得進去。」

Claude 會整理素材、寫成單一 HTML 檔、跑檢查腳本，再用手機寬度預覽。用到 skill 裡還沒測過的寫法時，它會先做一張測試卡，請你貼進 App 確認。

## 五條主要規則

1. 整份最多 50,000 字元，標籤、樣式、內嵌圖片的 base64 都算在內。
2. 不能有 JavaScript。互動要靠 `<details>`、單選按鈕和核取方塊加 `<label>`，或 `tabindex` 加 `:focus`。
3. `<style>` 的內容不要用 `<`，連 CSS 註解也算。`<` 後面接英文字母或數字時（例如註解寫了 `<div>`，或 `@media (width<600px)`），App 會把整個 `<style>` 拿掉。實測 `<` 後面留空格不會被拿掉，但最保險還是完全不用。
4. 圖片、字型等外部資源一律用完整的 `https://` 網址。字型只能從 Google Fonts 載入（用 `<style>` 裡的 `@import`），或用 data: 內嵌。
5. 先照手機寬度設計，320px 到 390px 寬也要排得好。

完整的支援狀況見 [references/support.md](references/support.md)。

## 修好前後

![左邊是樣式被拿掉的頁面，只剩純文字和單選按鈕；右邊是改寫後的版本，有標題、光邊外框和分頁](docs/before-after.webp)

左邊是模擬貼進 App 後的畫面：這份檔案的 CSS 註解裡寫了 `<div>`，`@property` 也寫了 `<angle>`，整段樣式被拿掉，只剩純文字和三顆沒有樣式的單選按鈕——分頁切不動，是因為 `:checked` 的規則也在那段樣式裡。右邊是照規則改寫後的版本：分頁改用 `<details name>`，旋轉光邊改成轉動 `::before` 的漸層。

## 檢查腳本

![檢查腳本的輸出：broken.html 有 4 個錯誤，fixed.html 沒有錯誤](docs/checker.webp)

```
python scripts/check_html.py 檔案.html
```

只用 Python 標準函式庫，不必另外安裝套件。它會算字數，列出 `<style>`、style 屬性、data: 內嵌各佔多少，再把問題分成三種：

- 錯誤：一定要改，例如 `<script>`、`<style>` 裡像標籤的 `<`（後面接英文字母或數字）、`<button>`、`<form>`、`#錨點` 連結、超過 50,000 字元。
- 警告：確認過再決定，例如 `<style>` 裡其他的 `<`、還沒測過的寫法、Google Fonts 以外的字型來源。
- 參考：2,000 字元以上的內嵌內容，方便找出最佔字數的地方。

有錯誤時結束代碼是 1，沒有錯誤是 0。

## 資料夾內容

| 檔案 | 內容 |
|---|---|
| `SKILL.md` | Claude 讀的主要說明：規則、工作流程、檔案骨架 |
| `references/support.md` | 支援狀況總表，每種寫法標成可用、不能用或未測 |
| `references/patterns.md` | 18 種寫法的程式碼範例，包含收合分頁、單選按鈕分頁、點一下顯示、旋轉光邊、只載用到的字 |
| `references/conflict-test.html` | 測試卡：官方清單和實測不一致的寫法，貼進 App 就能一次看出哪些有效 |
| `scripts/check_html.py` | 檢查腳本 |
| `README.md`、`docs/` | 給人看的說明和配圖，skill 本身用不到 |

## 注意

- 支援狀況是測試當時的 App 版本和裝置測出來的，App 改版後結果可能不同。
- App 編輯頁的「可以用與不能用的」有一份官方清單（2026 年 12 月版），全文抄在 support.md，但只列大類，細節還是靠實測補。support.md 裡「App 怎麼過濾」一節是從測試結果推測的。
- 標成「未測」的寫法，例如 `@font-face` 直接指向 fonts.gstatic.com、`:has()` 搭配 `:focus` 控制頁面別處的內容，要用之前先做測試卡貼進 App 確認。

## 回報問題、提出修改

發現規則有錯、有新的 App 測試結果，或想提出修改，可以用下面兩種方式：

- **GitHub Issues**：[開一則新的 issue](https://github.com/kimmchii-app/kimmchii-app.github.io/issues/new?title=%5Bloveydovey-html%5D%20&body=%E6%83%B3%E5%9B%9E%E5%A0%B1%E7%9A%84%E6%98%AF%EF%BC%9A%EF%BC%88%E9%8C%AF%E8%AA%A4%E3%80%81%E6%96%B0%E7%9A%84%E6%B8%AC%E8%A9%A6%E7%B5%90%E6%9E%9C%E6%88%96%E4%BF%AE%E6%94%B9%E5%BB%BA%E8%AD%B0%EF%BC%89%0A%0A%E7%94%A8%E5%88%B0%E7%9A%84%E5%AF%AB%E6%B3%95%EF%BC%9A%0A%E5%9C%A8%20App%20%E8%A3%A1%E7%9C%8B%E5%88%B0%E7%9A%84%E7%B5%90%E6%9E%9C%EF%BC%9A%0A%E6%89%8B%E6%A9%9F%E5%9E%8B%E8%99%9F%E5%92%8C%20App%20%E7%89%88%E6%9C%AC%EF%BC%9A%0A)，標題會自動加上 `[loveydovey-html]`。需要 GitHub 帳號。
- **私訊**：Threads [@kimmchii.obg](https://www.threads.com/@kimmchii.obg)。

回報 App 測試結果時，請附上用到的寫法、在 App 裡看到的結果，以及手機型號和 App 版本。
