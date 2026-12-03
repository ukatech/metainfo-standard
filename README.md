[![English](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/United-Kingdom.png)](./README_EN.md)
[![中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/China.png)](./README_CN.md)
[![日本語](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Japan.png)](./README_JP.md)

________

# 伺かで metainfo 標準を使いましょう

## metainfoとは？

metainfoは伺かを記述するための拡張可能な標準規格で、Webアプリケーションに必要な基本情報を含みます。  

## なぜ metainfo を使うのか？

[ゴーストキャプターさくら](http://buynowforsale.shillest.net/ghosts/)(GCS)を例に考えてみましょう。
現在のGCSでゴーストのプレビュー画像をカスタマイズするには、ユーザーが使うことのないapngファイルを1つか2つ、`shell/master` に置かなければなりません。  
これではプロジェクトのレイアウトが乱れるうえ、用途の違うファイルが混ざるので、プロジェクトの保守がしにくくなります。  
また、現在のGCSが提供するリンク先は作者のホームページだけで、自由に設定することができません。  
metainfoはこれらの問題を解決するために作られました。  

## metainfoの構造  

### 保管場所  

metainfoフォルダーは、ローカルのゴーストフォルダーの中ではなく、クラウドストレージのディレクトリに置くことをおすすめします。そうすれば常に最新の状態を保つことができ、ユーザーのローカルのストレージも占有しません。  
ゴーストがgithub上に独立したプロジェクトを持っている場合は、プロジェクトのデフォルトブランチのルートにmetainfoフォルダを置くことを推奨します。  
例えば `https://github.com/Taromati2/Taromati2` の場合、標準ではmetainfo フォルダを `https://github.com/Taromati2/Taromati2/tree/master/.ukagaka` に置きます (ここで `master` はデフォルトのブランチです)  

### GitHub トピック  

ゴーストがgithub上に独立したプロジェクトを持ち、metainfoフォルダも置いているなら、一部のウェブアプリケーションがゴーストを見つけられるように、プロジェクトに `ukagaka-ghost` トピックを付けることをお勧めします。  
（これは GitHub のリポジトリに付けるトピックの話で、下の [タグ](#タグ) とは別のものです。）  

### ファイル構成  

```filetree
/.ukagaka
    ├── descript.txt
    ├── /preview
    │   ├── sakura.png
    │   └── kero.png
    ├── icon.png
    ├── /links
    └── /infos
```

または

```filetree
/.ukagaka
    └── jump_to.txt
```

#### ファイルの説明  

- `descript.txt`: ゴーストの説明ファイルです。ウェブアプリケーションに基本情報を提供します。 
- `preview`: ゴーストのプレビューのフォルダです。ウェブアプリケーションにプレビュー画像を提供します (必須ではありません)  
- `icon.png`: ゴーストのアイコンファイルです。ウェブアプリケーションにアイコンを提供します (必須ではありません)  
- `links`: ゴーストのリンクのフォルダです。ウェブアプリケーションに、拡張できる関連リンクの情報を提供します（必須ではありません）。
- `infos`: ゴーストの情報のフォルダです。ウェブアプリケーションに、拡張できる追加の情報を提供します (必須ではありません)
- `jump_to.txt`: 新しいmetainfoフォルダへ移動させるためのファイルです（今のフォルダを使わなくなった場合にだけ使います）。  

#### 各ファイルの内容

##### `preview`

`preview`フォルダにはpngファイルをいくつでも置けますが、少なくとも2つのpngファイル（`sakura.png` と `kero.png`）を置くことを推奨します。  
動くプレビューを提供したい場合は、`preview` フォルダに `sakura.apng` と `kero.apng` という名前で保存しておくとよいでしょう。  
ゴーストに複数の相方がいる場合は、`kero1.png`, `kero2.png`, `kero3.png` のように名前を付けて追加できます。  

Webアプリケーションの開発者は、`preview`フォルダそのものも、その中のファイルも、なくてもよいものであることに注意してください。  

##### `descript.txt`

`descript.txt` は必須のファイルで、`UTF8` でエンコードし、次の形式に従わなければなりません。  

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

`://` の一部ではない `//` から行末まではコメントとして扱い、解析しません。  
ファイルの先頭には `//meta info` が必要です。  
次の項目は必須です。  
`type`: 種類 (今後の標準の拡張に備えたもの)、`ghost` でなければならない  
`name`: 名前  
`craftman`: 製作者  
`craftmanurl`: 製作者へのリンク  
`uuid`: 一意な識別子、詳しくは [UUID規格](#uuid) を参照  
`languages`: ゴーストが対応する言語。複数ある場合は `,` で区切る。  
`type` が `ghost` である場合は、次の項目も必須です。  
`sakura.name`: メインキャラ（`\0`）の名前  
ゴーストに相方がいるとは限らないので、`kero.name`は省略できます（必須ではありません）。  
`kero.name`: 相方（`\1`）の名前 (相方が複数いる場合は `kero1.name`, `kero2.name` などで区別できる)  

次の項目は省略できます。  
`has_terms`: 利用規約([`terms.txt`](https://ssp.shillest.net/ukadoc/manual/manual_directory.html))があるかどうか (ない場合は 0、ある場合は 1、書かれていない場合は 0)  
`icon`: アイコンのリンク (書かれていない場合は、metainfo フォルダにある `icon.png` (ファイルがある場合))  
`uuid_base`: uuidの衝突を防ぐためのuuidベース (詳細は [UUID標準](#uuid) を参照)  
`tags`: ゴーストの特徴を表すタグ。複数ある場合は `,` で区切る (詳細は [タグ](#タグ) を参照)  

##### `links`

`links`フォルダには、関連するリンクの情報を書いたtxtファイルをいくつでも置くことができます。標準では次のファイルを定めています（どれも必須ではありません）。

- `mirror_repo.txt`: ゴーストのファイルをこのリポジトリで更新していない場合は、ミラーリポジトリへのリンクをこのファイルに書くことができます。 
  リンクは github リポジトリのリンクである必要があります。  
- `nar_release_repo.txt`: ゴーストのnarファイルをこのリポジトリでリリースしていない場合は、narをリリースしているリポジトリへのリンクをこのファイルに書くことができます。  
  リンクは github リポジトリのリンクである必要があります。

これらのファイルには、次のようにURLを1つだけ書くことができます（末尾に空行がいくつあってもかまいません）。  

**nar_release_repo.txt**

```txt
https://github.com/Taromati2/package-factory


```

もっと多くの情報やコメントを含む、複雑な内容にすることもできます。  
この場合、ファイルは `UTF8` でエンコードすべきです。また、`://` の一部ではない `//` から行末まではコメントとみなし、解析すべきではありません。  

**nar_release_repo.txt**

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

この場合、`link` フィールドは必須で、ほかのフィールドは省略できます。  
`nar_file_name` フィールドは `nar_release_repo.txt` で使います。リポジトリのリリースにあるnarファイルのうち、どれをゴーストの nar ファイルとみなすかをウェブアプリケーションに伝えます。  

ほかのファイルはサードパーティによる拡張に任せます。今後、この標準で新しいファイルを定める可能性もあります。  
汎用ではないサードパーティの拡張では、ファイル名にウェブアプリケーションの名前か略称を含めるべきです（例：`GCS_link.txt`）。

##### `infos`

`infos`フォルダには、Webアプリケーション向けの関連情報を書いたtxtファイルを、必要なだけ置くことができます。 

## タグ

metainfo の `descript.txt` の `tags` 項目に、ゴーストの特徴を表すタグを書くことができます。  
ウェブアプリケーションはこれをゴーストの検索・絞り込み・一覧表示に使うことができます。  
metainfo フォルダを持たないゴーストも、`ghost/descript.txt` に `metainfo.tags` として書くことができます（[ghost/descript.txt に metainfo の項目を書く](#ghostdescripttxt-に-metainfo-の項目を書く) を参照）。  

### 書き方

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- タグを `,` で区切って並べます。各タグの前後の空白は無視され、空のタグも無視されます。
- タグに `,` と `//` を含めることはできません。
- 1つのタグは32文字まで、タグの数は20個までを目安とします。アプリケーションはこれを超えた分を無視してかまいません。
- タグは作者の自己申告です。

### 推奨タグ

よく使われそうなタグを [`recommended_tags.csv`](./recommended_tags.csv) にまとめています。  

- `id` 列が推奨タグのIDです。`ja`・`zh`・`en` 列は各言語での表示名、`aliases` 列は同じタグとみなす別名（`|` 区切り）です。
- `category` 列は分類です（`rating`: 年齢区分、`warning`: 注意書き、`origin`: 出自、`character`: キャラクター、`mood`: 雰囲気・世界観、`feature`: 機能、`status`: 状態）。
- タグにはIDを書くことを推奨しますが、表示名や別名で書いてもかまいません。アプリケーションはそれらを同じタグとして扱います。
- 一覧にないタグも自由に書くことができます。
- 言語・キャラクターの人数・SHIORI の種類のように、ほかの項目やゴーストのファイルからわかることはタグにしません。

年齢区分のタグ（`all-ages`、`r15`、`r18`）は1つだけ書きます。  

- 複数書かれていた場合、アプリケーションはいちばん厳しいものを採用します。
- どれも書かれていない場合、年齢区分は「不明」です。アプリケーションはこれを全年齢向けとみなしてはいけません。

### ウェブアプリケーション向けの規則

- タグを比較するときは、前後の空白を除き、NFKC で正規化し、英字の大文字・小文字とひらがな・カタカナを区別しません。そのうえで、推奨タグの表示名と別名は、そのIDと同じタグとして扱います。
- 推奨タグは利用者の言語に合わせた表示名で表示してかまいません。それ以外のタグは書かれたとおりに表示します。
- アプリケーションが独自に付けるタグ（管理者が付けるタグなど）は、作者が書いたタグと区別して表示すべきです。

## ghost経由でmetainfoフォルダに誘導する  

ゴーストの開発者には、`ghost/descript.txt` に `metainfo` フィールドを書き、続けてmetainfoフォルダのURLを書くことを推奨します。そうすれば、特定のアプリケーションがゴーストからmetainfoフォルダにたどり着けます。  
`ghost/descript.txt` に `githubrepo` フィールドを書き、続けて github プロジェクトの url を書いても同じ効果があり、両方を同時に書くこともできます。  
例

```txt
//...
mousecursor.grip,./img/curs/hand_grip.cur
//
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
githubrepo,https://github.com/Taromati2/Taromati2
```

metainfoを持たないゴーストは、この方法でmetainfoとuuidを追加できます。

### ghost/descript.txt に metainfo の項目を書く

metainfo の `descript.txt` に書ける項目は、`ghost/descript.txt` にも頭に `metainfo.` を付けて書くことができます。  
ゴーストの `descript.txt` にもとからない項目（`tags`、`languages`、`uuid_base` など）も書けます。metainfo フォルダを持たないゴーストでも使えます。  
例

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
metainfo.tags,original,female,ほのぼの
metainfo.languages,Simplified Chinese
```

- プレフィクスのない `metainfo` 項目は、これまでどおり metainfo フォルダの URL です。`metainfo.` で始まる項目とは別のものです。
- 同じ項目が複数の場所に書かれている場合、アプリケーションは次の順に採用します。
  1. metainfo フォルダの `descript.txt` の `<項目名>`
  2. `ghost/descript.txt` の `metainfo.<項目名>`
  3. `ghost/descript.txt` の `<項目名>`（`name`、`sakura.name`、`kero.name`、`craftman`、`craftmanurl`、`homeurl` のように、ゴーストの `descript.txt` に同じ意味の項目がもとからあるものに限る）
- `icon` は、ゴーストの `descript.txt` ではタスクトレイアイコンのファイル、metainfo では画像のリンクで、意味が違います。ゴーストの `icon` を metainfo の `icon` の代わりに使ってはいけません。`metainfo.icon` は使えます。
- `ghost/descript.txt` の文字コードとコメントの扱いは、ゴーストの `descript.txt` の規則（`charset` など）に従います。値の途中に `//` を書かないでください。

## uuid

同じゴーストに別のバージョンや別のブランチが存在しうるため、uuidが必要です。  
ウェブアプリケーションはuuidを使って、名前が同じでも実際には異なるバージョンを区別することができます。  

UUIDはmetainfoフォルダのアドレスやhomeurlを追加・変更すると変わることがあるため、1つのゴーストが過去のUUIDを複数持つことがあります。  

### UUIDの生成

UUIDを生成する仕組みに興味がなければ、[uuid-genner](https://ukatech.github.io/metainfo-standard/uuid-genner/)でUUIDを直接生成することができます。  
UUIDは次の手順で生成します。  

1. ゴーストがmetainfoフォルダを持っている場合は、そのURLを`uuidvalue`として使います。  
  ゴーストがmetainfoフォルダを持っていない場合は、そのhomeurlを`uuidvalue`として使います。  
  ゴーストがhomeurlを持っていない場合は、その名前を`uuidvalue`として使います。  
2. ゴーストが`uuid_base`フィールドを持っている場合は、その内容を`uuidvalue`の後ろに付け足します。  
3. `uuidvalue`を末尾に改行を付けずに`UTF8`でエンコードし、MD5でハッシュ値を求め、その結果をbase64でエンコードします。  

例えば、`https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/`から生成されるUUIDは`R5dVNluBvKjtQqjP0dAuoA==`です。  

### ローカルでのUUIDの計算

ゴーストは、アプリケーションがネットワークに接続しなくてもUUIDを計算できるだけの情報を持つべきです。  
そのために、次のようにします。  
ゴーストがmetainfoフォルダを持っている場合は、そのURLを`descript.txt`に記録します。  
ゴーストのmetainfoに`uuid_base`フィールドがある場合は、それを`descript.txt`に`metainfo.uuid_base`として記録します（アプリケーションは、以前の書き方である`uuid_base`も受け付けるべきです）。  

### UUIDの検証

アプリケーションは、新しいゴーストをキャプチャまたは受信したときに、そのゴーストのUUIDを検証して情報が正しいかを確かめ、別のゴーストと混同しないようにすべきです。  
UUIDの検証では、metainfoフォルダにアクセスし、`jump_to.txt`ファイルがあるかどうかを確認します。ファイルがあれば、アプリケーションはそのゴーストのmetainfoフォルダのURLとUUIDを更新する必要があります。  
metainfoフォルダのアドレスが変わるとUUIDも変わることがあるため、1つのゴーストが過去のUUIDを複数持つことがあります。  
アプリケーションは、ゴーストに関するリクエストや処理を組み立てるときに、UUIDでゴーストを区別すべきではありません。代わりにmetainfoフォルダのURLを含め、UUIDの検証が最新の情報に基づいて行われるようにすべきです。  
アプリケーションは、ゴーストの過去のUUIDをキャッシュして高速に照合してかまいませんが、照合に失敗したときはキャッシュを更新すべきです。  
UUIDの検証に失敗した場合、アプリケーションはそのゴーストの登録を拒否すべきです。  

**重要：** metainfoフォルダのアドレスを持たないゴーストは、homeurlまたはmetainfoフィールドでmetainfoフォルダのアドレスを指定するまで、同じ名前でmetainfoフォルダのアドレスを持つゴーストと同じゴーストとみなすべきではありません。  
既存のゴーストにUUIDを追加する方法については、[ghost経由でmetainfoフォルダに誘導する](#ghost経由でmetainfoフォルダに誘導する)を参照してください。  

### 制限事項

UUIDはhomeurlを持つゴーストを混同やすり替えから守りますが、過去にhomeurlを持っていなかったゴーストをすり替えから守ることはできません。  
