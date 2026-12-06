[![English](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/United-Kingdom.png)](./README_EN)
[![简体中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/China.png)](./README_CN)
[![繁體中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Taiwan.png)](./README_TW)
[![日本語](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Japan.png)](./README_JA)

________

# 伺かで metainfo 標準を使いましょう

## metainfoとは？

metainfoはゴーストの「名刺」にあたる情報を、決まった形でまとめて書いておくための標準です。ゴーストの名前、作者、紹介用の画像、特徴を表すタグなどを入れます。ゴーストを紹介するWebサイトや、手元のゴーストを管理するツール（この文書では「アプリ」と呼びます）が、これを読んでゴーストの情報を正しく扱えるようになります。

metainfoの実体は `.ukagaka` という名前のフォルダ（以下「metainfoフォルダ」）です。中には情報を書いた `descript.txt` と、必要に応じて画像などのファイルを入れます。

metainfoフォルダは次の2か所に同じ内容で置くことを推奨します。

- ゴーストの配布物（NAR）とネットワーク更新に含めて、ゴーストの中に置く
- GitHubなどのネット上にも置く

```mermaid
flowchart LR
    A["ゴーストの作者"] -->|"作る"| B[".ukagaka フォルダ"]
    B -->|"NARとネットワーク更新に含める"| C["ゴーストの中の .ukagaka"]
    B -->|"GitHubなどに置く"| D["ネット上の .ukagaka"]
    C -->|"読む"| E["手元で動くアプリ<br>（ゴースト管理ツールなど）"]
    D -->|"読む"| F["Webサービス<br>（ゴースト紹介サイトなど）"]
```

## なぜmetainfoを使うのか？

[ゴーストキャプターさくら](http://buynowforsale.shillest.net/ghosts/)（GCS）を例に考えてみましょう。現在のGCSでゴーストの紹介画像を自分で決めるには、ユーザーが使うことのないapngファイルを1つか2つ、`shell/master` に置かなければなりません。これではプロジェクトの中身が乱れるうえ、用途の違うファイルが混ざるので、保守がしにくくなります。また、GCSが用意するリンク先は作者のホームページだけで、自由に設定できません。

metainfoはこれらの問題を解決するために作られました。

## この文書の読み方

| あなたは | 読むところ |
|---|---|
| ゴーストの作者で、タグだけ書きたい | [タグだけ書きたい方へ](#タグだけ書きたい方へ) |
| ゴーストの作者で、まず使ってみたい | [かんたんガイド](#かんたんガイド) |
| ファイルや項目の書き方を詳しく知りたい | [書き方の詳細](#書き方の詳細) |
| UUIDとは何かを知りたい | [UUID](#uuid) |
| metainfoを読むアプリを作っている | [アプリ開発者向け](#アプリ開発者向け) |

### 用語

- ゴーストのdescript.txt: ゴーストのフォルダにある `ghost/master/descript.txt` です。ゴーストの設定を書くファイルです。
- metainfoのdescript.txt: `.ukagaka/descript.txt` です。名前は同じですが、ゴーストのdescript.txtとは別のファイルです。この文書では最後まで、2つを呼び分けます。
- URL: ネット上の住所です。
- UUID: ゴーストを見分けるための識別用の文字列です。
- NAR: ゴーストを配布するときにまとめるファイルです。
- ネットワーク更新: ネット上のファイルを使って、導入済みのゴーストを最新にする仕組みです。

## タグだけ書きたい方へ

タグを書くだけなら、必要なのは `.ukagaka/descript.txt` の1ファイルだけです。画像や、ネット上の置き場所はなくてもかまいません。

ゴーストの `homeurl` がわかるなら、[descript.txt を作るページ](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=ja)がかんたんです。`homeurl` を入れると `ghost/master/descript.txt` を読み取って `.ukagaka/descript.txt` の下書きができ、タグもそのページで選べます。サーバーによっては読み取れないので、そのときは `ghost/master/descript.txt` の中身を貼り付けてください。

自分で書く場合は次の手順です。

1. ゴーストのフォルダの直下に `.ukagaka` フォルダを作り、その中に `descript.txt` を作ります。
2. 次のように書きます。`tags` の行がタグで、ほかの行は必須の項目です。

   ```txt
   //meta info
   type,ghost
   name,サンプルゴースト
   uuid,（手順3で作ったUUID）
   sakura.name,さくら
   kero.name,うにゅう
   craftman,作者名
   craftmanurl,https://example.com/
   languages,Japanese
   tags,original,female,r15,ほのぼの
   ```

3. [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) の最初の欄に、ゴーストのdescript.txtの `homeurl` を入れてUUIDを作り、`uuid` の行に書きます。`homeurl` がなければ、ゴーストの名前を入れます。
4. `.ukagaka` を、ゴーストのNARとネットワーク更新に含めます。含まれているかは[同梱するときの確認](#同梱するときの確認)で確かめます。

推奨タグは、アプリによっては利用者の言語に合わせた表示名で表示されます。タグの書き方と推奨タグは[タグ](#タグ)にあります。年齢区分のタグ（`all-ages`、`r15`、`r18`）は1つだけ書きます。

あとからネット上の置き場所を決めてmetainfoフォルダのURLを使うようになると、UUIDが変わります。そのときは[かんたんガイド](#かんたんガイド)の手順に沿って、UUIDを作り直してください。

## かんたんガイド

ゴーストの作者がmetainfoを用意して配布するまでの流れです。

### できあがりの形

```filetree
(ゴーストのフォルダ)
    ├── ghost
    ├── shell
    └── .ukagaka               ← これを新しく作る
        ├── descript.txt
        ├── preview
        │   ├── sakura.png
        │   └── kero.png
        └── icon.png
```

`preview` と `icon.png` はなくてもかまいません。必要なのは `descript.txt` だけです。

### 手順

#### 1. `.ukagaka` を作る

ゴーストのフォルダの直下（`ghost` や `shell` と同じ階層）に、`.ukagaka` というフォルダを作ります。

#### 2. ネット上の置き場所を決める

GitHubにゴーストのプロジェクトがあるなら、プロジェクトのデフォルトブランチのルートに、同じ `.ukagaka` フォルダを置きます。例えば `https://github.com/Taromati2/Taromati2` の場合は `https://github.com/Taromati2/Taromati2/tree/master/.ukagaka` です（`master` がデフォルトブランチのとき）。GitHubを使わない場合は、クラウドストレージのフォルダでもかまいません。

この置き場所のURLが、metainfoフォルダのURLになります。GitHubの場合は `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` の形で書きます。末尾の `/` を含めて1文字でも違えば別のURLになり、UUIDも変わります。

#### 3. UUIDを作る

[uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) に手順2のURLを入れると、UUIDができます。しくみは[UUID](#uuid)の節にあります。

#### 4. metainfoのdescript.txtを書く

[descript.txt を作るページ](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=ja)で、`homeurl` から下書きを作ることもできます。自分で書く場合は `.ukagaka/descript.txt` を次のように書きます。必須の項目だけの最小の例です。1行目の `//meta info` は必須です。

```txt
//meta info
type,ghost
name,サンプルゴースト
uuid,（手順3で作ったUUID）
sakura.name,さくら
kero.name,うにゅう
craftman,作者名
craftmanurl,https://example.com/
languages,Japanese
```

文字コードは `UTF8` にします。ほかの項目は[書き方の詳細](#metainfoのdescripttxt)にあります。

#### 5. ゴーストのdescript.txtにURLを書く

`ghost/master/descript.txt` に、手順2のURLを `metainfo` 項目として書きます。アプリはこれを手がかりにして、ネット上のmetainfoフォルダにたどり着き、UUIDも計算します。

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
```

#### 6. NARとネットワーク更新に含める

`.ukagaka` を、ゴーストのNARとネットワーク更新に含めます。含まれていないことがあるので、次の「同梱するときの確認」で確かめてください。

#### 7. （GitHubを使う場合）トピックを付ける

GitHubに独立したプロジェクトがあり、metainfoフォルダも置いているなら、一部のWebアプリがゴーストを見つけられるように、プロジェクトに `ukagaka-ghost` トピックを付けることをお勧めします。これはGitHubのリポジトリに付けるトピックのことで、[タグ](#タグ)とは別のものです。

#### ネット上に置き場所がない場合

手順2・3・5を省いても、`.ukagaka` をゴーストに含められます。ただしURLがないので、UUIDはゴーストのdescript.txtの `homeurl` から作ります（`homeurl` もなければ名前から作ります）。

### 同梱するときの確認

`.ukagaka` をゴーストの中に入れておくと、アプリがネットにつながなくてもゴーストの情報を読めます。ネットワーク更新でも、ほかのファイルと一緒に最新になります。画像を入れるとゴーストの配布物が大きくなるので、`preview` の画像と `icon.png` はなるべく小さくしてください。

`.ukagaka` が配布物や更新ファイルから漏れないよう、次を確かめてください。

- `.narignore` と `.updateignore` に、`.ukagaka` を除外する行がないか。`.*` のように、`.` で始まる名前をまとめて除外するパターンも対象です。
- `developer_options.txt` の除外設定に、`.ukagaka` が入っていないか。
- `.narinclude` と `.updateinclude` を使っているなら、`.ukagaka` を書き足したか。
- Windowsで `.ukagaka` に隠し属性を付けていないか。SSPの「更新ファイル作成」は隠しファイルを更新ファイルに入れません。
- NARと更新ファイル（`updates2.dau`）を作ったあとで、`.ukagaka` の中身が入っているか。

これらの設定ファイルの詳細は[ukadocの説明](https://ukatech.shillest.net/ukadoc-spec/descript_install.html#narignore-updateignore-narinclude-updateinclude)に、ゴーストのフォルダ全体の構成は[ukadocの「全体の構成」](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)にあります。

## 書き方の詳細

### metainfoフォルダの中身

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

フォルダを移したときだけ、次の形にします。

```filetree
.ukagaka
    └── jump_to.txt
```

| ファイル・フォルダ | 必須か | 役割 |
|---|---|---|
| `descript.txt` | 必須 | ゴーストの基本情報を書いたファイル |
| `preview` | 省略できる | 紹介用の画像のフォルダ |
| `icon.png` | 省略できる | ゴーストのアイコン画像 |
| `links` | 省略できる | 関連リンクを書くフォルダ。拡張できる |
| `infos` | 省略できる | アプリ向けの追加の情報を書くフォルダ。拡張できる |
| `jump_to.txt` | 移転のときだけ | 新しいmetainfoフォルダへ案内するファイル。今のフォルダを使わなくなったときにだけ使う。アプリが移転に気づけるよう、ネット上のフォルダに置く。ゴーストの中の `.ukagaka` に置いてもかまわないが、アプリが移転を確かめるのはネット上のフォルダなので、あまり意味はない |

### metainfoのdescript.txt

`descript.txt` は必須のファイルです。文字コードは `UTF8` にします。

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

書き方の決まりは次のとおりです。

- 1行に1項目、`項目名,値` の形で書きます。
- ファイルの先頭の行は `//meta info` にします。必須です。
- `://` の一部ではない `//` から行末まではコメントとして扱います。アプリはコメントを読み取るべきではありません。

項目の一覧です。

| 項目 | 必須か | 意味 |
|---|---|---|
| `type` | 必須 | 種類。今後の標準の拡張に備えた項目で、`ghost` でなければならない |
| `name` | 必須 | ゴーストの名前 |
| `craftman` | 必須 | 制作者 |
| `craftmanurl` | 必須 | 制作者へのリンク |
| `uuid` | 必須 | ゴーストの識別用の文字列。詳しくは[UUID](#uuid)を参照 |
| `languages` | 必須 | ゴーストが対応する言語。英語の名前で書き、複数あるときは `,` で区切る。詳しくは[languagesの書き方](#languagesの書き方)を参照 |
| `sakura.name` | `type` が `ghost` のとき必須 | メインキャラ（`\0`）の名前 |
| `kero.name` | 省略できる | 相方（`\1`）の名前。相方がいないゴーストもあるので、必須ではない。相方が複数いるときは `kero1.name`、`kero2.name` のように書いて区別する |
| `has_terms` | 省略できる | 利用規約（[`terms.txt`](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)）があるか。ないときは `0`、あるときは `1`。書かなければ `0` |
| `icon` | 省略できる | アイコン画像のリンク。書かなければ、metainfoフォルダの `icon.png`（ファイルがあるとき）を使う |
| `homeurl` | 省略できる | ゴーストのdescript.txtの `homeurl` と同じ意味の値 |
| `uuid_base` | 省略できる | UUIDが重ならないよう、URLの後ろに足す文字列。詳しくは[UUID](#uuid)を参照 |
| `tags` | 省略できる | ゴーストの特徴を表すタグ。複数あるときは `,` で区切る。詳しくは[タグ](#タグ)を参照 |

### languagesの書き方

`languages` には、ゴーストが対応する言語を、英語の名前で書きます。名前は Unicode CLDR（国際的な言語名のデータ）が使う英語の言語名にそろえ、複数あるときは `,` で区切ります。

```txt
languages,Japanese,English
```

| 言語 | 書く値 |
|---|---|
| 日本語 | `Japanese` |
| 英語 | `English` |
| 簡体字中国語 | `Simplified Chinese` |
| 繁体字中国語 | `Traditional Chinese` |
| 韓国語 | `Korean` |
| ドイツ語 | `German` |
| ロシア語 | `Russian` |
| フランス語 | `French` |
| スペイン語 | `Spanish` |

- 一覧にない言語も同じ形の英語名で自由に書けます。
- 大文字・小文字は区別されませんが、一覧のとおりに書くことを推奨します。

### preview

`preview` フォルダには画像を何枚でも置けます。次のように名前を付けることを推奨します。

- 少なくとも、メインキャラの `sakura.png` と相方の `kero.png` の2枚を置きます。
- 動くプレビューを提供したいときは、`sakura.apng` と `kero.apng` の名前で置きます。
- 相方が複数いるときは、`kero1.png`、`kero2.png`、`kero3.png` のように名前を付けて足します。

アプリの開発者の方へ。`preview` フォルダそのものも、その中のファイルも、なくてよいものです。

### links

`links` フォルダには関連するリンクの情報を書いたtxtファイルをいくつでも置けます。標準では次の2つのファイルを定めています。どちらも必須ではありません。

- `mirror_repo.txt`: ゴーストのファイルをこのリポジトリで更新していないときに、ミラーリポジトリへのリンクを書きます。リンクはGitHubのリポジトリのリンクにします。
- `nar_release_repo.txt`: ゴーストのNARをこのリポジトリでリリースしていないときに、NARをリリースしているリポジトリへのリンクを書きます。リンクはGitHubのリポジトリのリンクにします。

これらのファイルには次のようにURLを1つだけ書けます。末尾に空行がいくつあってもかまいません。

`nar_release_repo.txt`

```txt
https://github.com/Taromati2/package-factory


```

もっと多くの情報やコメントを書くこともできます。その場合、ファイルの文字コードは `UTF8` にします。`://` の一部ではない `//` から行末まではコメントとして扱い、アプリは読み取るべきではありません。

`nar_release_repo.txt`

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

この形のときは `link` が必須で、ほかの項目は省略できます。`nar_file_name` は `nar_release_repo.txt` で使う項目です。リポジトリのリリースにNARが複数あるときに、どれをゴーストのNARとみなすかをアプリに伝えます。

ほかのファイルは第三者による拡張に任せます。今後、この標準で新しいファイルを定める可能性もあります。汎用ではない第三者の拡張では、ファイル名にアプリの名前か略称を含めることを推奨します（例: `GCS_link.txt`）。

### infos

`infos` フォルダにはアプリ向けの関連情報を書いたtxtファイルを必要なだけ置けます。

## タグ

metainfoのdescript.txtの `tags` 項目に、ゴーストの特徴を表すタグを書けます。アプリはこれを、ゴーストの検索、絞り込み、一覧表示に使えます。

### 書き方

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- タグを `,` で区切って並べます。各タグの前後の空白は無視し、空のタグも無視します。
- タグに `,` と `//` を含めることはできません。
- 1つのタグは32文字まで、タグの数は20個までを目安にします。アプリはこれを超えた分を無視してかまいません。
- タグは作者の自己申告です。

### 推奨タグ

よく使われそうなタグを [`recommended_tags.csv`](./recommended_tags.csv) にまとめています。

- `id` 列が推奨タグのIDです。`ja`、`zh`、`en` 列は各言語での表示名で、`aliases` 列は同じタグとみなす別名（`|` 区切り）です。
- `category` 列は分類です（`rating`: 年齢区分、`warning`: 注意書き、`origin`: 出自、`character`: キャラクター、`mood`: 雰囲気・世界観、`feature`: 機能、`status`: 状態）。
- タグにはIDを書くことを推奨します。表示名や別名で書いてもかまいません。アプリはそれらを同じタグとして扱います。
- 一覧にないタグも自由に書けます。
- 言語、キャラクターの人数、SHIORIの種類のように、ほかの項目やゴーストのファイルからわかることはタグにしません。

年齢区分のタグ（`all-ages`、`r15`、`r18`）は1つだけ書きます。

- 複数書かれていたときは、アプリはいちばん厳しいものを採用します。
- どれも書かれていないときは、年齢区分は「不明」です。アプリはこれを全年齢向けとみなしてはいけません。

アプリがタグを比べるときの規則は、[アプリ開発者向け](#タグの扱い)にあります。

## ゴーストのdescript.txtに書く項目

ゴーストの開発者には `ghost/master/descript.txt` に次の項目を書くことを推奨します。アプリがゴーストからmetainfoフォルダにたどり着けるようになり、ネットにつながなくてもUUIDを計算できます。

| 項目 | 書く内容 |
|---|---|
| `metainfo` | ネット上のmetainfoフォルダのURL。ゴーストがmetainfoフォルダを持つときに書く |
| `githubrepo` | ゴーストのGitHubプロジェクトのURL。`metainfo` と同じ効果があり、両方を同時に書いてもよい |
| `homeurl` | `homeurl` を持つゴーストが `metainfo` も `githubrepo` も書かないときに、直接書く。UUIDの元になる |
| `uuid_base` | metainfoのdescript.txtに `uuid_base` を書いたときだけ、同じ値を書く |

```txt
//...
mousecursor.grip,./img/curs/hand_grip.cur
//
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
githubrepo,https://github.com/Taromati2/Taromati2
uuid_base,（metainfoのdescript.txtと同じ値）
```

- `githubrepo` だけが書かれているゴーストは、metainfoフォルダがプロジェクトのデフォルトブランチの `.ukagaka` にあるものとして扱われます。
- `homeurl` を持つゴーストは `metainfo`（または `githubrepo`）か `homeurl` のいずれかを書きます。両方書いてもかまいません。`homeurl` を持たないゴーストは、UUIDが名前から作られるので、どれも書かなくてかまいません。
- metainfoを持たないゴーストも、この項目を書けばmetainfoとUUIDを追加できます。
- ゴーストのdescript.txtの文字コードとコメントの扱いは、ゴーストのdescript.txtの規則（`charset` など）に従います。

### 廃止した書き方

以前はmetainfoのdescript.txtに書ける項目をゴーストのdescript.txtにも、頭に `metainfo.` を付けて書けるとしていました（`metainfo.tags`、`metainfo.languages`、`metainfo.uuid_base` など）。この書き方は廃止しました。`.ukagaka` をゴーストの中に置けば、同じ情報をmetainfoのdescript.txtから読めるためです。

- 新しく書かないでください。アプリはこれらの項目を読まなくてかまいません。
- `metainfo.uuid_base` は `uuid_base` に書き直してください。

## UUID

同じ名前のゴーストが複数あったり、同じゴーストに別のバージョンや別のブランチがあったりするため、UUIDが必要です。アプリはUUIDを使って、名前が同じでも実際には別のゴーストを見分けられます。

UUIDはmetainfoフォルダのURLやhomeurlを追加・変更すると変わることがあります。そのため、1つのゴーストが過去のUUIDを複数持つことがあります。

### UUIDの作り方

しくみに興味がなければ、[uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) でUUIDを作れます。しくみは次のとおりです。

```mermaid
flowchart LR
    A["uuidvalue を決める"] --> B["uuid_base があれば<br>後ろに足す"]
    B --> C["UTF8 にして<br>MD5 を求める"]
    C --> D["base64 にする"]
    D --> E["UUID"]
```

1. `uuidvalue` を決めます。
   - ゴーストがmetainfoフォルダを持つときは、そのURLを `uuidvalue` にします。
   - metainfoフォルダを持たないときは、ゴーストのdescript.txtに書かれたhomeurlを `uuidvalue` にします。
   - homeurlも持たないときは、ゴーストの名前を `uuidvalue` にします。
2. ゴーストが `uuid_base` を持つときは、その内容を `uuidvalue` の後ろに付け足します。
3. `uuidvalue` を、末尾に改行を付けずに `UTF8` にします。MD5でハッシュ値を求め、結果のバイナリをbase64にします。

例えば `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` から作ったUUIDは `R5dVNluBvKjtQqjP0dAuoA==` です。

### ネットにつながずにUUIDを計算する

ゴーストは、アプリがネットにつながなくてもUUIDを計算できるだけの情報を、自分で持つべきです。そのために次のようにします。

- ゴーストがmetainfoフォルダを持つときは、そのURLをゴーストのdescript.txtの `metainfo` に書きます。
- ゴーストがmetainfoフォルダを持たず `homeurl` を持つときは、`homeurl` をゴーストのdescript.txtに直接書きます。
- metainfoのdescript.txtに `uuid_base` があるときは、ゴーストのdescript.txtにも `uuid_base` として書きます。

### 制限事項

UUIDが守れるのは、homeurlを持つゴーストが別のゴーストと混同されたり、すり替えられたりすることです。過去にhomeurlを持っていなかったゴーストは、すり替えから守れません。

## アプリ開発者向け

metainfoを読むアプリを作る方に向けた、規則のまとめです。

### どのmetainfoを読むか

ゴーストの中の `.ukagaka` はネット上の `.ukagaka` と同じ内容の写しです。アプリの種類によって、先に読むほうを使い分けます。

| アプリの種類 | 先に読む | もう一方 |
|---|---|---|
| 手元で動くアプリ（ゴースト管理ツールなど） | ゴーストの中の `.ukagaka` | ネット上の `.ukagaka` |
| Webサービス（ゴースト紹介サイトなど） | ネット上の `.ukagaka` | ゴーストの中の `.ukagaka` |

- 先に読むほうが見つからないときは、もう一方を使ってかまいません。
- ネット上のmetainfoフォルダはゴーストのdescript.txtの `metainfo`（または `githubrepo`）からたどれます。`githubrepo` だけが書かれているときは、プロジェクトのデフォルトブランチの `.ukagaka` にあるものとして扱います。
- `jump_to.txt` は、ネット上のmetainfoフォルダに置かれます。ゴーストの中の `.ukagaka` に置かれていてもかまいませんが、移転の確認はネット上のmetainfoフォルダで行います。
- `preview` フォルダそのものも、その中のファイルも、なくてよいものです。

### 項目の採用順

同じ内容の項目が複数の場所に書かれているときは、次の順に採用します。

1. metainfoのdescript.txtの `<項目名>`
2. ゴーストのdescript.txtの `<項目名>`（`name`、`sakura.name`、`kero.name`、`craftman`、`craftmanurl`、`homeurl` のように、ゴーストのdescript.txtに同じ意味の項目がもとからあるものに限る）

`icon` は意味が違います。ゴーストのdescript.txtではタスクトレイアイコンのファイルで、metainfoでは画像のリンクです。ゴーストの `icon` を、metainfoの `icon` の代わりに使ってはいけません。

### languagesの扱い

- 値を比べるときは、前後の空白を除き、大文字・小文字を区別しません。
- SSPの言語一覧にある `Chinese-Simplified` と `Chinese-Traditional` は、別名として受け付けてかまいません。それぞれ `Simplified Chinese` と `Traditional Chinese` と同じ言語として扱います。
- 一覧にない値は書かれたとおりに扱います。
- 言語コード（`ja`、`zh-Hans` など）から名前を作るときは、ブラウザの `Intl.DisplayNames` が英語で返す名前が、上の一覧の値と一致します。

### タグの扱い

- タグを比べるときは、前後の空白を除き、NFKCで正規化し、英字の大文字・小文字とひらがな・カタカナを区別しません。そのうえで、推奨タグの表示名と別名は、そのIDと同じタグとして扱います。
- 推奨タグは利用者の言語に合わせた表示名で表示してかまいません。それ以外のタグは書かれたとおりに表示します。
- アプリが独自に付けるタグ（管理者が付けるタグなど）は、作者が書いたタグと区別して表示すべきです。

### UUIDの検証

- アプリは新しいゴーストをキャプチャまたは受信したときに、そのゴーストのUUIDを検証して情報が正しいかを確かめ、別のゴーストと混同しないようにすべきです。
- 検証ではネット上のmetainfoフォルダにアクセスして `jump_to.txt` があるかどうかを確認します。ファイルがあれば、アプリはそのゴーストのmetainfoフォルダのURLとUUIDを更新する必要があります。
- metainfoフォルダのアドレスが変わるとUUIDも変わることがあるため、1つのゴーストが過去のUUIDを複数持つことがあります。
- アプリはゴーストに関するリクエストや処理を組み立てるときに、UUIDでゴーストを区別すべきではありません。代わりにmetainfoフォルダのURLを含めて、UUIDの検証が最新の情報に基づいて行われるようにすべきです。
- アプリはゴーストの過去のUUIDをキャッシュして高速に照合してかまいません。照合に失敗したときは、キャッシュを更新すべきです。
- UUIDの検証に失敗したときは、アプリはそのゴーストの登録を拒否すべきです。

**重要:** metainfoフォルダのアドレスを持たないゴーストは、homeurlまたは `metainfo` 項目でmetainfoフォルダのアドレスを指定するまで、同じ名前でmetainfoフォルダのアドレスを持つゴーストと同じゴーストとみなすべきではありません。既存のゴーストにUUIDを追加する方法は、[ゴーストのdescript.txtに書く項目](#ゴーストのdescripttxtに書く項目)を参照してください。
