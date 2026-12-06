[![English](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/United-Kingdom.png)](./README_EN)
[![简体中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/China.png)](./README_CN)
[![繁體中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Taiwan.png)](./README_TW)
[![日本語](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Japan.png)](./README_JA)

________

# 偽春菜用 metainfo 標準

## 什麼是 metainfo？

metainfo 是以固定格式寫下 ghost「名片」資訊的標準，其中包含 ghost 的名稱、作者、預覽圖、描述特徵的標籤等。介紹 ghost 的網站，以及管理本機 ghost 的工具（本文稱為「應用程式」）讀取它，就能正確地處理 ghost 的資訊。

metainfo 本身是一個名為 `.ukagaka` 的資料夾（以下稱為「metainfo 資料夾」）。資料夾中放著寫有資訊的 `descript.txt`，以及依需要放入的圖片等檔案。

我們建議把同一個 metainfo 資料夾放在兩個地方：

- 放進 ghost 本身：包含在 ghost 的發佈包（nar）和網路更新中
- 同時放在 GitHub 等網路上

```mermaid
flowchart LR
    A["ghost 作者"] -->|"建立"| B[".ukagaka 資料夾"]
    B -->|"包含在 nar 和網路更新中"| C["ghost 內的 .ukagaka"]
    B -->|"放到 GitHub 等處"| D["網路上的 .ukagaka"]
    C -->|"讀取"| E["在本機執行的應用程式<br>（ghost 管理工具等）"]
    D -->|"讀取"| F["web 服務<br>（ghost 介紹網站等）"]
```

## 為什麼用 metainfo？

以 GCS（[Ghost Captor Sakura](http://buynowforsale.shillest.net/ghosts/)）為例。現版本的 GCS 中，要自訂 ghost 的預覽圖，你需要在 `shell/master` 存放一或兩個使用者根本用不到的 apng 檔案。這不僅擾亂了專案配置，也讓不同用途的檔案混在一起，不利於專案維護。此外，GCS 所提供的跳轉連結只能跳轉至作者的首頁，無法自訂。

metainfo 就是為了解決這些問題而誕生的。

## 本文件的讀法

| 你是 | 請閱讀 |
|---|---|
| 只想寫標籤的 ghost 作者 | [只想寫標籤的人](#只想寫標籤的人) |
| 想先試試 metainfo 的 ghost 作者 | [快速指南](#快速指南) |
| 想詳細了解檔案和項目的寫法 | [詳細說明](#詳細說明) |
| 想了解 uuid 是什麼 | [uuid](#uuid) |
| 正在開發讀取 metainfo 的應用程式 | [給應用程式開發者](#給應用程式開發者) |

### 術語

- ghost 的 descript.txt：ghost 資料夾中的 `ghost/master/descript.txt`。ghost 用來寫自身設定的檔案。
- metainfo 的 descript.txt：`.ukagaka/descript.txt`。名稱相同，但與 ghost 的 descript.txt 是不同的檔案。本文從頭到尾都會區分這兩個檔案。
- url：網路上的位址。
- uuid：用來區分 ghost 的識別字串。
- nar：發佈 ghost 時打包成的檔案。
- 網路更新：利用網路上的檔案，把已安裝的 ghost 更新到最新的機制。

## 只想寫標籤的人

只想寫標籤的話，只需要 `.ukagaka/descript.txt` 這一個檔案。圖片和網路上的存放位置都不是必須的。

如果知道 ghost 的 `homeurl`，用 [descript.txt 產生頁面](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=zh-Hant)最簡單。輸入 `homeurl`，就會讀取 `ghost/master/descript.txt`，並產生 `.ukagaka/descript.txt` 的草稿。標籤也可以在該頁面中選擇。有些伺服器無法讀取，這時請貼上 `ghost/master/descript.txt` 的內容。

自己編寫的話，步驟如下。

1. 在 ghost 資料夾的正下方建立 `.ukagaka` 資料夾，並在其中建立 `descript.txt`。
2. 依下面的方式書寫。`tags` 這一行是標籤，其餘各行是必須的項目。

   ```txt
   //meta info
   type,ghost
   name,範例 ghost
   uuid,（步驟 3 中產生的 uuid）
   sakura.name,さくら
   kero.name,うにゅう
   craftman,作者名
   craftmanurl,https://example.com/
   languages,Traditional Chinese
   tags,original,female,r15,ほのぼの
   ```

3. 在 [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) 的第一個輸入框中填入 ghost 的 descript.txt 裡的 `homeurl` 來產生 uuid，並寫在 `uuid` 這一行。若沒有 `homeurl`，則填入 ghost 的名稱。
4. 把 `.ukagaka` 包含在 ghost 的 nar 和網路更新中。是否已經包含，請參照[打包前的確認](#打包前的確認)檢查。

寫入推薦標籤的話，應用程式可以依使用者的語言顯示對應的顯示名稱。標籤的寫法和推薦標籤詳見[標籤](#標籤)。年齡分級標籤（`all-ages`、`r15`、`r18`）只寫一個。

之後如果確定了網路上的存放位置，並開始使用 metainfo 資料夾的 url，uuid 就會變化。這時請依照[快速指南](#快速指南)的步驟重新產生 uuid。

## 快速指南

這是 ghost 作者準備並發佈 metainfo 的流程。

### 完成後的樣子

```filetree
(ghost 資料夾)
    ├── ghost
    ├── shell
    └── .ukagaka               ← 新建這個
        ├── descript.txt
        ├── preview
        │   ├── sakura.png
        │   └── kero.png
        └── icon.png
```

`preview` 和 `icon.png` 不是必須的，只有 `descript.txt` 是必須的。

### 步驟

#### 1. 建立 `.ukagaka`

在 ghost 資料夾的正下方（與 `ghost` 和 `shell` 同一層）建立名為 `.ukagaka` 的資料夾。

#### 2. 決定網路上的存放位置

如果 ghost 在 GitHub 上有獨立的專案，就把同樣的 `.ukagaka` 資料夾放在專案預設分支的根目錄下。例如 `https://github.com/Taromati2/Taromati2`，應放在 `https://github.com/Taromati2/Taromati2/tree/master/.ukagaka`（這裡的 `master` 是預設分支）。不使用 GitHub 的話，雲端儲存的資料夾也可以。

這個存放位置的 url 就是 metainfo 資料夾的 url。在 GitHub 上，寫成 `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` 的形式。包括結尾的 `/` 在內，哪怕有一個字元不同，也會被當作不同的 url，uuid 也會隨之變化。

#### 3. 產生 uuid

把步驟 2 的 url 填入 [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/)，即可得到 uuid。原理見 [uuid](#uuid) 一節。

#### 4. 編寫 metainfo 的 descript.txt

也可以用 [descript.txt 產生頁面](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=zh-Hant)，根據 `homeurl` 產生草稿。自己編寫的話，依下面的方式編寫 `.ukagaka/descript.txt`。這是只含必須項目的最小範例。第一行的 `//meta info` 是必須的。

```txt
//meta info
type,ghost
name,範例 ghost
uuid,（步驟 3 中產生的 uuid）
sakura.name,さくら
kero.name,うにゅう
craftman,作者名
craftmanurl,https://example.com/
languages,Traditional Chinese
```

編碼使用 `UTF8`。其他項目見[詳細說明](#metainfo-的-descripttxt)。

#### 5. 在 ghost 的 descript.txt 中寫入 url

在 `ghost/master/descript.txt` 中，把步驟 2 的 url 寫成 `metainfo` 項目。應用程式以此為線索找到網路上的 metainfo 資料夾，並計算 uuid。

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
```

#### 6. 包含在 nar 和網路更新中

把 `.ukagaka` 包含在 ghost 的 nar 和網路更新中。它可能會被漏掉，所以請用下面的「打包前的確認」檢查。

#### 7.（使用 GitHub 的話）加上 topic

如果 ghost 在 GitHub 上有獨立的專案，並且專案中設立了 metainfo 資料夾，我們建議給專案加上 `ukagaka-ghost` topic，以便一些 web 應用程式能夠辨識到你的 ghost。這裡說的是 GitHub 儲存庫的 topic，與[標籤](#標籤)不同。

#### 網路上沒有存放位置的話

即使省略步驟 2、3、5，也可以把 `.ukagaka` 包含在 ghost 中。但由於沒有 url，uuid 將由 ghost 的 descript.txt 中的 `homeurl` 產生（若也沒有 `homeurl`，則由名稱產生）。

### 打包前的確認

如果 ghost 中帶有 `.ukagaka`，應用程式即使不連線也能讀取 ghost 的資訊。透過網路更新，它也會與其他檔案一起保持最新。放入圖片會讓 ghost 的發佈包變大，所以 `preview` 中的圖片和 `icon.png` 請盡量做小。

請確認 `.ukagaka` 沒有被發佈包或更新檔案漏掉：

- `.narignore` 和 `.updateignore` 中，是否有排除 `.ukagaka` 的行？像 `.*` 這樣把以 `.` 開頭的名稱一併排除的寫法也算。
- `developer_options.txt` 的排除設定中，是否包含 `.ukagaka`？
- 如果使用 `.narinclude` 和 `.updateinclude`，是否已把 `.ukagaka` 加進去？
- 在 Windows 中，是否給 `.ukagaka` 設定了隱藏屬性？SSP 的「建立更新檔案」不會把隱藏檔案放進更新檔案。
- 建立 nar 和更新檔案（`updates2.dau`）之後，其中是否包含 `.ukagaka` 的內容？

這些設定檔的詳細說明見 [ukadoc 的說明](https://ukatech.shillest.net/ukadoc-spec/descript_install.html#narignore-updateignore-narinclude-updateinclude)，ghost 資料夾整體的結構見 [ukadoc 的「整體結構」](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)（日文，另有機器翻譯版）。

## 詳細說明

### metainfo 資料夾的內容

```filetree
.ukagaka
    ├── descript.txt
    ├── preview
    │   ├── sakura.png
    │   └── kero.png
    ├── icon.png
    ├── links
    └── infos
```

只有在資料夾搬遷時，才使用下面的形式：

```filetree
.ukagaka
    └── jump_to.txt
```

| 檔案・資料夾 | 是否必須 | 作用 |
|---|---|---|
| `descript.txt` | 必須 | 寫有 ghost 基本資訊的檔案 |
| `preview` | 可省略 | 預覽圖資料夾 |
| `icon.png` | 可省略 | ghost 的圖示圖片 |
| `links` | 可省略 | 存放相關連結的資料夾，可擴充 |
| `infos` | 可省略 | 存放提供給應用程式的其他資訊的資料夾，可擴充 |
| `jump_to.txt` | 僅搬遷時 | 指向新 metainfo 資料夾的檔案。只在目前的資料夾廢棄時使用。放在網路上的資料夾中，讓應用程式能注意到搬遷。也可以放在 ghost 內的 `.ukagaka` 中，但應用程式是在網路上的資料夾中確認搬遷的，所以意義不大 |

### metainfo 的 descript.txt

`descript.txt` 檔案是必須的，編碼使用 `UTF8`。

```txt
//meta info
type,ghost
name,Taromati2
uuid,R5dVNluBvKjtQqjP0dAuoA==
sakura.name,橘花
kero.name,斗和
has_terms,1
icon,https://github.com/Taromati2/other/raw/master/discord_app/kikka_eye_open.png
homeurl,https://raw.githubusercontent.com/Taromati2/stable-mirror/master/Taromati2/
craftman,8 and other contributors
craftmanurl,https://github.com/Taromati2/Taromati2/blob/master/docs/CONTRIBUTORS.md
languages,Simplified Chinese	//,Japanese,English may be available in future
tags,original,female,ほのぼの
```

書寫規則如下：

- 每行寫一個項目，格式為 `項目名,值`。
- 檔案的第一行必須是 `//meta info`。
- 任何非 `://` 開頭的 `//` 直至行尾都會被視為註解，應用程式不應解析註解。

項目一覽：

| 項目 | 是否必須 | 含義 |
|---|---|---|
| `type` | 必須 | 類型（以便日後標準擴充），必須為 `ghost` |
| `name` | 必須 | ghost 的名稱 |
| `craftman` | 必須 | 製作者 |
| `craftmanurl` | 必須 | 製作者連結 |
| `uuid` | 必須 | ghost 的識別字串，詳見 [uuid](#uuid) |
| `languages` | 必須 | ghost 支援的自然語言。用英文名稱書寫，如有多個，用 `,` 分隔。詳見 [languages 的寫法](#languages-的寫法) |
| `sakura.name` | `type` 為 `ghost` 時必須 | 使魔 `\0` 的名稱 |
| `kero.name` | 可省略 | 使僕 `\1` 的名稱。考慮到 ghost 不一定有使僕，所以不是必須的。若有多個使僕，可以用 `kero1.name`、`kero2.name` 等等來區分 |
| `has_terms` | 可省略 | 是否有條款（[`terms.txt`](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)）。0 為否，1 為是，不寫預設為 0 |
| `icon` | 可省略 | 圖示連結。不寫則預設為 metainfo 資料夾中的 `icon.png`（若檔案存在） |
| `homeurl` | 可省略 | 與 ghost 的 descript.txt 中的 `homeurl` 含義相同的值 |
| `uuid_base` | 可省略 | 為防止 uuid 碰撞，附加在 url 後面的字串，詳見 [uuid](#uuid) |
| `tags` | 可省略 | 描述 ghost 特徵的標籤，如有多個，用 `,` 分隔，詳見[標籤](#標籤) |

### languages 的寫法

`languages` 中，用英文名稱寫出 ghost 支援的語言。名稱與 Unicode CLDR（國際通用的語言名稱資料）使用的英文語言名稱一致。有多個時，用 `,` 分隔。

```txt
languages,Japanese,English
```

| 語言 | 要寫的值 |
|---|---|
| 日語 | `Japanese` |
| 英語 | `English` |
| 簡體中文 | `Simplified Chinese` |
| 繁體中文 | `Traditional Chinese` |
| 韓語 | `Korean` |
| 德語 | `German` |
| 俄語 | `Russian` |
| 法語 | `French` |
| 西班牙語 | `Spanish` |

- 清單中沒有的語言，也可以用同樣形式的英文名稱自由寫入。
- 不區分大小寫，但建議依清單中的寫法書寫。

### preview

`preview` 資料夾中可以存放任意數量的圖片。建議依下面的方式命名：

- 至少存放兩張圖片：使魔用的 `sakura.png` 和使僕用的 `kero.png`。
- 如果想提供動態預覽圖，請分別命名為 `sakura.apng` 和 `kero.apng`。
- 如果 ghost 有多個使僕，可以這樣追加命名：`kero1.png`、`kero2.png`、`kero3.png` 等等。

給應用程式開發者：整個 `preview` 資料夾的提供是可選的，其中的任何內容也都是可選的。

### links

`links` 資料夾中可以存放任意數量的 txt 檔案，用來寫相關連結資訊。標準中規定的檔案有以下兩個，均非必須：

- `mirror_repo.txt`：若 ghost 的檔案內容不在此儲存庫進行更新，可以在此檔案中寫入鏡像儲存庫連結。連結應該是一個 GitHub 儲存庫連結。
- `nar_release_repo.txt`：若 ghost 的 nar 檔案不在此儲存庫進行發佈，可以在此檔案中寫入 nar 發佈儲存庫的連結。連結應該是一個 GitHub 儲存庫連結。

這些檔案的內容可以是單個 url，後面可以有任意數量的空行，如這樣：

`nar_release_repo.txt`

```txt
https://github.com/Taromati2/package-factory


```

也可以寫入更多的資訊以及註解。這種情況下，檔案的編碼使用 `UTF8`，並且任何非 `://` 開頭的 `//` 直至行尾都會被視為註解，應用程式不應解析。

`nar_release_repo.txt`

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

這種形式中，`link` 是必須的，其他項目可省略。`nar_file_name` 是 `nar_release_repo.txt` 中的項目，在一個 release 中有多個 nar 檔案時，用來告知應用程式應該將哪個 nar 檔案視為 ghost 的 nar 檔案。

其餘的檔案留給第三方進行標準擴充，日後不排除新增標準規定檔案的可能性。對於不通用的第三方擴充檔案，建議在檔名中加入應用程式的名字或縮寫，如 `GCS_link.txt`。

### infos

`infos` 資料夾中可以存放任意數量的 txt 檔案，用來寫應用程式需要的相關資訊。

## 標籤

可以在 metainfo 的 descript.txt 的 `tags` 項目中寫入描述 ghost 特徵的標籤。應用程式可以用它來搜尋、篩選和列出 ghost。

### 寫法

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- 用 `,` 分隔各個標籤。每個標籤前後的空白會被忽略，空標籤也會被忽略。
- 標籤中不能包含 `,` 和 `//`。
- 以每個標籤 32 個字元以內、標籤數量 20 個以內為準。超出的部分應用程式可以忽略。
- 標籤是作者的自我申報。

### 推薦標籤

常用的標籤整理在 [`recommended_tags.csv`](./recommended_tags.csv) 中。

- `id` 欄是推薦標籤的 ID。`ja`、`zh`、`en` 欄是各語言的顯示名稱，`aliases` 欄是視為同一標籤的別名（用 `|` 分隔）。
- `category` 欄是分類（`rating`：年齡分級，`warning`：內容提示，`origin`：出處，`character`：角色，`mood`：氛圍與世界觀，`feature`：功能，`status`：狀態）。
- 建議寫 ID，但也可以寫顯示名稱或別名，應用程式會將它們視為同一標籤。
- 也可以自由寫入清單中沒有的標籤。
- 語言、角色人數、SHIORI 種類等可以從其他項目或 ghost 檔案得知的資訊，不應寫成標籤。

年齡分級標籤（`all-ages`、`r15`、`r18`）只寫一個。

- 若寫了多個，應用程式應採用最嚴格的那個。
- 若一個都沒寫，年齡分級為「未知」，應用程式不得將其視為全年齡。

應用程式比較標籤時的規則，見[給應用程式開發者](#標籤的處理)。

## 在 ghost 的 descript.txt 中寫入的項目

建議 ghost 開發者在 `ghost/master/descript.txt` 中寫入下面的項目。這樣應用程式可以從 ghost 找到 metainfo 資料夾，也可以在不連線的情況下計算 uuid。

| 項目 | 寫入的內容 |
|---|---|
| `metainfo` | 網路上的 metainfo 資料夾的 url。ghost 有 metainfo 資料夾時寫入 |
| `githubrepo` | ghost 的 GitHub 專案的 url。與 `metainfo` 效果相同，也可以同時寫入 |
| `homeurl` | 有 `homeurl` 的 ghost 在既不寫 `metainfo` 也不寫 `githubrepo` 時，直接寫入。它是 uuid 的來源 |
| `uuid_base` | 僅當在 metainfo 的 descript.txt 中寫了 `uuid_base` 時，在這裡寫入相同的值 |

```txt
//...
mousecursor.grip,./img/curs/hand_grip.cur
//
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
githubrepo,https://github.com/Taromati2/Taromati2
uuid_base,（與 metainfo 的 descript.txt 中相同的值）
```

- 只寫了 `githubrepo` 的 ghost，其 metainfo 資料夾會被視為位於專案預設分支的 `.ukagaka`。
- 有 `homeurl` 的 ghost，應當在 descript.txt 中寫入 `metainfo`（或 `githubrepo`）或 `homeurl` 中的任一個，也可以兩者都寫。沒有 `homeurl` 的 ghost，其 uuid 由名稱產生，所以什麼都不寫也可以。
- 沒有 metainfo 的 ghost 也可以透過寫入這些項目來追加 metainfo 和 uuid。
- ghost 的 descript.txt 的字元編碼和註解的處理，遵循 ghost 的 descript.txt 的規則（如 `charset`）。

### 已廢止的寫法

標準以前規定，metainfo 的 descript.txt 中可以寫的項目，也可以加上 `metainfo.` 前綴寫在 ghost 的 descript.txt 中（如 `metainfo.tags`、`metainfo.languages`、`metainfo.uuid_base`）。這種寫法已廢止。只要把 `.ukagaka` 放進 ghost 裡，就可以從 metainfo 的 descript.txt 中讀取同樣的資訊。

- 請不要再新寫。應用程式不必讀取這些項目。
- 請把 `metainfo.uuid_base` 改寫為 `uuid_base`。

## uuid

考慮到同名 ghost、或同一 ghost 的不同版本和不同分支可能會存在，所以 uuid 是必要的。應用程式可以透過 uuid 來區分實際上不同的同名 ghost。

uuid 可能因為 metainfo 資料夾的 url 或 homeurl 的追加或變更而變化，所以同一個 ghost 可能有多個歷史 uuid。

### uuid 的產生

若你對 uuid 原理不關心，可以直接使用 [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) 產生 uuid。原理如下：

```mermaid
flowchart LR
    A["決定 uuidvalue"] --> B["若有 uuid_base<br>則附加在後面"]
    B --> C["以 UTF8 編碼<br>並計算 MD5"]
    C --> D["base64 編碼"]
    D --> E["uuid"]
```

1. 決定 `uuidvalue`。
   - 若 ghost 有 metainfo 資料夾，將其 url 作為 `uuidvalue`。
   - 若 ghost 沒有 metainfo 資料夾，將 ghost 的 descript.txt 中寫的 homeurl 作為 `uuidvalue`。
   - 若 ghost 也沒有 homeurl，將其名稱作為 `uuidvalue`。
2. 若 ghost 有 `uuid_base`，將其內容附加在 `uuidvalue` 後。
3. 將 `uuidvalue` 以 `UTF8` 編碼並且結尾無換行，然後計算其 md5 雜湊值，並對得到的二進位結果進行 base64 編碼。

如 `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` 所產生的 uuid 為 `R5dVNluBvKjtQqjP0dAuoA==`。

### 不連線計算 uuid

ghost 應當自身攜帶足夠的資訊，使應用程式可以在不連線的前提下計算出其 uuid。為此：

- 若 ghost 有 metainfo 資料夾，應當在 ghost 的 descript.txt 的 `metainfo` 中記錄其 url。
- 若 ghost 沒有 metainfo 資料夾但有 `homeurl`，應當把 `homeurl` 直接寫在 ghost 的 descript.txt 中。
- 若 metainfo 的 descript.txt 中有 `uuid_base`，應當在 ghost 的 descript.txt 中也以 `uuid_base` 的形式記錄。

### 限制

uuid 能保護已有 homeurl 的 ghost 不被混淆或頂替，但無法保護歷史中沒有 homeurl 的 ghost 不被頂替。

## 給應用程式開發者

這是寫給開發讀取 metainfo 的應用程式的人的規則彙整。

### 讀取哪個 metainfo

ghost 內的 `.ukagaka`，是與網路上的 `.ukagaka` 內容相同的副本。依應用程式的種類，優先讀取的一方不同。

| 應用程式的種類 | 優先讀取 | 另一方 |
|---|---|---|
| 在使用者本機執行的應用程式（ghost 管理工具等） | ghost 內的 `.ukagaka` | 網路上的 `.ukagaka` |
| web 服務（ghost 介紹網站等） | 網路上的 `.ukagaka` | ghost 內的 `.ukagaka` |

- 找不到優先讀取的一方時，可以使用另一方。
- 網路上的 metainfo 資料夾，可以透過 ghost 的 descript.txt 中的 `metainfo`（或 `githubrepo`）找到。只寫了 `githubrepo` 時，視為 metainfo 資料夾位於專案預設分支的 `.ukagaka`。
- `jump_to.txt` 會放在網路上的 metainfo 資料夾中。ghost 內的 `.ukagaka` 中也可以有它，但搬遷的確認是在網路上的 metainfo 資料夾中進行的。
- 整個 `preview` 資料夾的提供是可選的，其中的任何內容也都是可選的。

### 項目的採用順序

同樣內容的項目寫在多處時，依以下順序採用：

1. metainfo 的 descript.txt 中的 `<項目名>`
2. ghost 的 descript.txt 中的 `<項目名>`（僅限 `name`、`sakura.name`、`kero.name`、`craftman`、`craftmanurl`、`homeurl` 等 ghost 的 descript.txt 中原本就有且含義相同的項目）

`icon` 的含義不同：在 ghost 的 descript.txt 中是工作列系統匣圖示檔案，在 metainfo 中是圖片連結。不得用 ghost 的 `icon` 代替 metainfo 的 `icon`。

### languages 的處理

- 比較值時，去除前後空白，不區分英文字母大小寫。
- SSP 的語言清單中的 `Chinese-Simplified` 和 `Chinese-Traditional`，可以作為別名接受。分別視為與 `Simplified Chinese` 和 `Traditional Chinese` 相同的語言。
- 清單中沒有的值，按原樣處理。
- 根據語言代碼（如 `ja`、`zh-Hans`）產生名稱時，瀏覽器的 `Intl.DisplayNames` 以英文回傳的名稱，與上面清單中的值一致。

### 標籤的處理

- 比較標籤時，去除前後空白，以 NFKC 進行正規化，不區分英文字母大小寫以及平假名與片假名。在此基礎上，推薦標籤的顯示名稱和別名應視為與其 ID 相同的標籤。
- 推薦標籤可以依照使用者的語言顯示對應的顯示名稱，其他標籤按原樣顯示。
- 應用程式自行加入的標籤（如管理員加入的標籤）應與作者寫入的標籤區分顯示。

### uuid 驗證

- 應用程式應當在擷取到或接收到新的 ghost 時，對其 uuid 進行驗證以檢查資訊合法性，避免任何混淆不同 ghost 的可能。
- 驗證時，存取網路上的 metainfo 資料夾並檢查是否有 `jump_to.txt` 檔案。若有，則應用程式需要更新此 ghost 的 metainfo 資料夾的 url 和其 uuid。
- 考慮到 uuid 可能因為 metainfo 資料夾位址的變更而變化，同一個 ghost 可能有多個歷史 uuid。
- 應用程式在建構與特定 ghost 相關的請求和邏輯時，不應使用 uuid 來區分 ghost，而是應當包含 metainfo 資料夾的 url，以便 uuid 驗證可以以最新的資訊為準。
- 允許應用程式快取 ghost 過去的 uuid 來實現快速比對，但應當在比對失敗時更新快取內容。
- 若驗證失敗，應用程式應當拒絕此 ghost 的相關註冊。

**重要：** 沒有 metainfo 資料夾位址的 ghost，不應和同名的有 metainfo 資料夾位址的 ghost 視為同一個 ghost，直到其透過 homeurl 或 `metainfo` 項目指定了 metainfo 資料夾位址。向已存在的 ghost 追加 uuid 的方法，詳見[在 ghost 的 descript.txt 中寫入的項目](#在-ghost-的-descripttxt-中寫入的項目)。
