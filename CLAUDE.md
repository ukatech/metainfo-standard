このリポジトリは、伺かの metainfo 標準（`.ukagaka` フォルダでゴーストの情報を配る規格）の文書である。

## 構成

| ファイル | 内容 |
|---|---|
| `README.md` | 入口。公開先の各言語版へのリンクと簡単な説明だけを置く |
| `README_JA.md` | 日本語版 |
| `README_EN.md` | 英語版 |
| `README_CN.md` | 簡体字中国語版 |
| `README_TW.md` | 繁体字中国語版 |
| `recommended_tags.csv` | 推奨タグの一覧（`id` `category` `ja` `zh` `en` `aliases`） |
| `uuid-genner/index.html` | UUID を作るページ。https://ukatech.shillest.net/metainfo-standard/uuid-genner/ で公開。外部ライブラリなしの1ファイルで、日本語・英語・簡体字・繁体字の文言と MD5 の実装を中に持つ |
| `descript-maker/index.html` | ゴーストの homeurl から ghost/master/descript.txt を読み取り、metainfo の descript.txt の下書きを作るページ。https://ukatech.shillest.net/metainfo-standard/descript-maker/ で公開。外部ライブラリなしの1ファイルで、4言語の文言を中に持ち、タグの選択肢は公開先の `recommended_tags.csv` を読む |
| `images/` | README の図（SVG）。言語ごとに `placement-<言語>.svg`（`.ukagaka` の置き場所と読むアプリ）と `uuid-<言語>.svg`（UUID の作り方）がある。`images/make-diagrams.py` が作る。mermaid の記法は GitHub で表示されないので使わない |

## 文書を直すとき

- 4つの言語版（`README_JA.md` `README_EN.md` `README_CN.md` `README_TW.md`）は、同じ構成・同じ規則で書く。仕様を変えるときは、4言語すべてに同じ変更を入れる。言語によって規格が食い違ってはいけない。
- 見出しの数とレベル、コードブロックの数は、4言語でそろえてある。直したあとは、ページ内リンク（`](#見出し)`）が切れていないかも確かめる。
- 図の文言や流れを変えるときは、`images/make-diagrams.py` の文言を直し、`python -I images/make-diagrams.py` で SVG を作り直す。README の図の代替テキスト（`![...](./images/...)` の `[...]`）も、図に合わせて4言語で直す。作り直したら、ブラウザで SVG を開いて、文字がはみ出していないか確かめる。
- 各 README の先頭にある言語切り替えの国旗リンクは、公開先（https://ukatech.shillest.net/metainfo-standard/）に合わせて、拡張子なし（`./README_JA`、`./README_EN` など）で書いてある。GitHub のリポジトリ上で開くと、このリンクは切れる。
- 日本語版は、非技術者にもわかる書き方にしてある。直したら yomiyasu スキルで推敲する。
- 文中の2つの `descript.txt` は、最後まで「ゴーストの descript.txt」（`ghost/master/descript.txt`）と「metainfo の descript.txt」（`.ukagaka/descript.txt`）に呼び分ける。
- 「必須」「推奨」「許可」の強さを変えない。「すべき」「してかまわない」「してはいけない」を言い換えるときは、強さを保つ。
- 必須項目や書式を変えたら、`descript-maker/index.html` の出力と、4言語の文言も直す。UUID の手順を変えたら、`uuid-genner` と `descript-maker` の両方の計算を直す。
- UUID の手順を変えたら、`uuid-genner/index.html` の計算と、4言語の文言（`I18N`）も直す。MD5 の実装は、既知の組（`https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` → `R5dVNluBvKjtQqjP0dAuoA==`、`https://ponadocs.shillest.net/claudia/.ukagaka/` → `tROxKgTVD9nx/bbZidTz2Q==`）で確かめられる。
- `recommended_tags.csv` を直したら、README の「推奨タグ」の説明（列の名前、`category` の値）と食い違わないか確かめる。

## ukadoc-spec への影響を確かめる

metainfo-standard を更新するときは、[ukadoc-spec](https://github.com/ukatech/ukadoc-spec)（SSP の公式仕様書 UKADOC の Markdown 版）の次のページに影響しないかを確かめ、必要なら ukadoc-spec 側も直す。ukadoc-spec は日本語の原稿が正本で、直したら翻訳を回し直す（手順は ukadoc-spec の `CLAUDE.md`）。

| 確かめる場所（ukadoc-spec） | 見ること |
|---|---|
| `descript/ghost/descript-txt/metainfo.md` | `metainfo` 項目の書き方、URL の扱い、UUID との関係 |
| `descript/ghost/descript-txt/githubrepo.md` | `githubrepo` だけのときの metainfo フォルダの場所、UUID の計算 |
| `descript/ghost/descript-txt/uuid_base.md` | ゴーストの descript.txt に書く `uuid_base` の書式。この標準では接頭辞なしの `uuid_base` |
| `manual/directory.md` | ゴーストのフォルダ構成の図と説明。`.ukagaka` の置き場所と、配布物・ネットワーク更新に含める推奨 |
| `list/propertysystem/property-system/general-property/uuid.md` と `metainfo.md` | UUID の計算手順、`metainfo` プロパティ |
| `spec/sstp/method_execute.md` | `GetGhostMetaInfoList` など、metainfo のURLを返す項目 |
| `descript/shell/descript-txt/metainfo.md` と `descript/balloon/descript-txt/metainfo.md` | シェルとバルーンの `metainfo` 項目 |
| `descript/install/narignore-updateignore-narinclude-updateinclude.md` と `spec/update-file/generation.md` | `.ukagaka` を NAR・更新ファイルに含めるときの除外設定、隠し属性 |

## 変更の記録

### 2026-12-06（追加）: 「ゴーストのdescript.txtに書く項目」を、最低限は1行の形に書き直した

- 項目ごとの表をやめ、ゴーストの状態ごとに書く1行を示す表にした。metainfo フォルダをネット上に置くなら `metainfo` か `githubrepo`、置かず `homeurl` を持つなら `homeurl`、どちらも持たないなら何も書かない。強さは推奨のまま。
- 「`homeurl` 以外は省略可」にはしなかった。ゴーストの descript.txt に `metainfo` がないと、SSP は metainfo フォルダの存在を知らず、`homeurl`（なければ名前）から UUID を計算する。metainfo の URL から作った `.ukagaka` の `uuid` と食い違い、UUID の検証に失敗するため。UUID の元は、今までどおり `metainfo` の URL が最優先である。
- かんたんガイドの手順5に、書かないと手順3の UUID と一致しないことを足した。「ネット上に置き場所がない場合」に、`homeurl` を descript.txt に書くことを足した。
- `uuid_base` は、metainfo の descript.txt に書いたときだけ、同じ値を書く。UUID の元の後ろに足されるので、書かないと UUID が食い違う。
- ukadoc-spec への影響: 3項目は推奨のままなので、直していない。

### 2026-12-06（追加）: ゴーストの descript.txt に書く項目は据え置き、`homeurl` の直書きを足した

- 「ゴーストの descript.txt に `metainfo` などを書くのがクリーンでない」という意見を検討した。3項目（`metainfo`・`githubrepo`・`uuid_base`）は、推奨のまま据え置く。理由は次のとおり。
  - SSP 2.9.35 が、この3項目をゴースト・シェル・バルーンの descript.txt から読み、`uuid` プロパティをネットなしで計算している。廃止すると、出荷済みの SSP とずれる。SSP は変えない。
  - 同梱した `.ukagaka` では代われない場面がある（同梱しないゴースト、同梱漏れ、既存ゴーストに後から UUID を足す経路、シェルとバルーン）。
  - ukadoc-spec に、SSP が同梱の `.ukagaka` を読むという記述はない。
- `.ukagaka/descript.txt` に、自分のネット上の URL を書く項目は足さない。したがって、同梱の `.ukagaka` とゴーストの descript.txt の URL が食い違う場面は生じない。
- 「`homeurl` を持つゴーストは、`metainfo`（または `githubrepo`）か `homeurl` のいずれかを descript.txt に書く。両方書いてもよい。`homeurl` を持たないゴーストは、UUID が名前から作られるので、何も書かなくてよい」を、「ゴーストのdescript.txtに書く項目」の表と箇条書き、「ネットにつながずにUUIDを計算する」に足した。強さは推奨のまま。`githubrepo` は `metainfo` の仲間として扱う。あわせて「UUIDの作り方」の手順1を「ゴーストのdescript.txtに書かれたhomeurl」に直した。計算手順は変えていない。明確化である。
- `homeurl` からネット上の metainfo フォルダ（`<homeurl>.ukagaka/`）を補完する規則は、標準に入れない。UUID を `homeurl` から直接作る既存の規則で足りるため。
- ukadoc-spec への影響: `list/propertysystem/property-system/general-property/uuid.md` に、`homeurl` は descript.txt の値を使うとすでに書かれている。直していない。

### 2026-12-06（追加）: `languages` の値を、Unicode CLDR の英語の言語名に決めた

- 以前は、値の形が定められていなかった（例の `Simplified Chinese` だけが手がかりだった）。
- `Japanese`、`English`、`Simplified Chinese`、`Traditional Chinese`、`Korean` のように、Unicode CLDR の英語の言語名で書く。ブラウザの `Intl.DisplayNames` が英語で返す名前と一致する。アプリは、前後の空白を除き、大文字・小文字を区別せずに比べる。一覧にない言語も自由に書ける。
- SSP の言語一覧（`ssp-langlist`）の `Chinese-Simplified`・`Chinese-Traditional` は、アプリが別名として受け付けてかまわない。
- ukadoc-spec には `languages` の説明がないので、影響はない。

### 2026-12-06（追加）: `jump_to.txt` をゴーストの中の `.ukagaka` にも置いてよいことにした

- `jump_to.txt` は、ネット上の metainfo フォルダに置く。ゴーストの中の `.ukagaka` に置いてもかまわないが、アプリが移転を確かめるのはネット上のフォルダなので、あまり意味はない。
- ukadoc-spec の「規格」欄（`INDEX.md`、`oldstyle/templates/sidemenu.html`、`oldstyle/templates/menu-header.html`）に、SAORI/1.0 と同じ形で metainfo-standard への外部サイトリンクを加えた。

### 2026-12-06: `.ukagaka` の同梱を推奨し、`metainfo.` 接頭辞を廃止した

- `.ukagaka` を、ネット上に置くだけでなく、ゴーストの配布物（NAR）とネットワーク更新にも含めることを推奨した。手元で動くアプリは同梱分を、Web サービスはネット上のものを先に読む。
- ゴーストの descript.txt に `metainfo.<項目名>` の形で書く方法（`metainfo.tags`、`metainfo.languages`、`metainfo.uuid_base` など）を廃止した。`metainfo.uuid_base` は接頭辞なしの `uuid_base` に戻した。これは、ukadoc-spec の `uuid_base.md` と `uuid.md`（SSP 2.9.35）が、接頭辞なしの `uuid_base` を読む前提であることに合わせている。
- 本文のパス `ghost/descript.txt` を、実際のパス `ghost/master/descript.txt` に直した。
- 全面改訂し、読み手ごとに「タグだけ書きたい方へ」「かんたんガイド」「書き方の詳細」「アプリ開発者向け」に分けた。繁体字中国語版（`README_TW.md`）を加えた。
- ukadoc-spec への影響:
  - `manual/directory.md` に `.ukagaka` を追記し、この標準へのリンクを張った。
  - `descript/ghost/descript-txt/metainfo.md` と `uuid_base.md` に、同梱の推奨と廃止した書き方への注記を足した。
  - NAR を作るときに `.`で始まるフォルダを既定で除外するかは、ukadoc-spec に記載がない。この標準は「除外設定を確かめ、作った NAR を開いて確かめる」と書くにとどめている。SSP の実装が確認できたら、`narignore-updateignore-narinclude-updateinclude.md` に追記する。
  - `manual/update.md` の、ネットワーク更新のファイル構成の図には、`.ukagaka` を載せていない。載せるかどうかは未決である。
