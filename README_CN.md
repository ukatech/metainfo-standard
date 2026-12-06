[![English](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/United-Kingdom.png)](./README_EN)
[![简体中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/China.png)](./README_CN)
[![繁體中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Taiwan.png)](./README_TW)
[![日本語](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Japan.png)](./README_JA)

________

# 伪春菜用metainfo标准

## 什么是metainfo？

metainfo是用固定格式写下ghost“名片”信息的标准，其中包含ghost的名称、作者、预览图、描述特征的标签等。介绍ghost的网站，以及管理本地ghost的工具（本文称为“应用”）读取它，就能正确地处理ghost的信息。

metainfo本身是一个名为`.ukagaka`的文件夹（以下称为“metainfo文件夹”）。文件夹中放着写有信息的`descript.txt`，以及按需要放入的图片等文件。

我们推荐把同一个metainfo文件夹放在两个地方：

- 放进ghost本身：包含在ghost的发布包（nar）和网络更新中
- 同时放在GitHub等网络上

```mermaid
flowchart LR
    A["ghost作者"] -->|"创建"| B[".ukagaka文件夹"]
    B -->|"包含在nar和网络更新中"| C["ghost内的.ukagaka"]
    B -->|"放到GitHub等处"| D["网络上的.ukagaka"]
    C -->|"读取"| E["本地运行的应用<br>（ghost管理工具等）"]
    D -->|"读取"| F["web服务<br>（ghost介绍网站等）"]
```

## 为什么用metainfo？

以GCS（[Ghost Captor Sakura](http://buynowforsale.shillest.net/ghosts/)）为例。现版本的GCS中，要自定义ghost的预览图，你需要在`shell/master`存放一或两个用户根本用不到的apng文件。这不仅扰乱了项目布局，也让不同用处的文件混在一起，不利于项目维护。此外，GCS所提供的跳转链接只能跳转至作者的主页，无法自定义。

metainfo就是为了解决这些问题而诞生的。

## 本文档的读法

| 你是 | 请阅读 |
|---|---|
| 只想写标签的ghost作者 | [只想写标签的人](#只想写标签的人) |
| 想先试试metainfo的ghost作者 | [快速指南](#快速指南) |
| 想详细了解文件和项目的写法 | [详细说明](#详细说明) |
| 想了解uuid是什么 | [uuid](#uuid) |
| 正在开发读取metainfo的应用 | [面向应用开发者](#面向应用开发者) |

### 术语

- ghost的descript.txt：ghost文件夹中的`ghost/master/descript.txt`。ghost用来写自身设置的文件。
- metainfo的descript.txt：`.ukagaka/descript.txt`。名称相同，但与ghost的descript.txt是不同的文件。本文从头到尾都会区分这两个文件。
- url：网络上的地址。
- uuid：用来区分ghost的识别字符串。
- nar：发布ghost时打包成的文件。
- 网络更新：利用网络上的文件，把已安装的ghost更新到最新的机制。

## 只想写标签的人

只想写标签的话，只需要`.ukagaka/descript.txt`这一个文件。图片和网络上的存放位置都不是必须的。

如果知道ghost的`homeurl`，用[descript.txt生成页面](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=zh)最简单。输入`homeurl`，就会读取`ghost/master/descript.txt`，并生成`.ukagaka/descript.txt`的草稿。标签也可以在该页面中选择。有些服务器无法读取，这时请粘贴`ghost/master/descript.txt`的内容。

自己编写的话，步骤如下。

1. 在ghost文件夹的正下方创建`.ukagaka`文件夹，并在其中创建`descript.txt`。
2. 按下面的方式书写。`tags`这一行是标签，其余各行是必须的项目。

   ```txt
   //meta info
   type,ghost
   name,示例ghost
   uuid,（步骤3中生成的uuid）
   sakura.name,さくら
   kero.name,うにゅう
   craftman,作者名
   craftmanurl,https://example.com/
   languages,Simplified Chinese
   tags,original,female,r15,ほのぼの
   ```

3. 在[uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/)的第一个输入框中填入ghost的descript.txt里的`homeurl`来生成uuid，并写在`uuid`这一行。若没有`homeurl`，则填入ghost的名称。
4. 把`.ukagaka`包含在ghost的nar和网络更新中。是否已经包含，请参照[打包前的确认](#打包前的确认)检查。

写入推荐标签的话，应用可以按用户的语言显示对应的显示名称。标签的写法和推荐标签详见[标签](#标签)。年龄分级标签（`all-ages`、`r15`、`r18`）只写一个。

之后如果确定了网络上的存放位置，并开始使用metainfo文件夹的url，uuid就会变化。这时请按照[快速指南](#快速指南)的步骤重新生成uuid。

## 快速指南

这是ghost作者准备并发布metainfo的流程。

### 完成后的样子

```filetree
(ghost文件夹)
    ├── ghost
    ├── shell
    └── .ukagaka               ← 新建这个
        ├── descript.txt
        ├── preview
        │   ├── sakura.png
        │   └── kero.png
        └── icon.png
```

`preview`和`icon.png`不是必须的，只有`descript.txt`是必须的。

### 步骤

#### 1. 创建`.ukagaka`

在ghost文件夹的正下方（与`ghost`和`shell`同一层）创建名为`.ukagaka`的文件夹。

#### 2. 决定网络上的存放位置

如果ghost在GitHub上有单独的项目，就把同样的`.ukagaka`文件夹放在项目默认分支的根目录下。例如`https://github.com/Taromati2/Taromati2`，应放在`https://github.com/Taromati2/Taromati2/tree/master/.ukagaka`（这里的`master`是默认分支）。不使用GitHub的话，云存储的文件夹也可以。

这个存放位置的url就是metainfo文件夹的url。在GitHub上，写成`https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/`的形式。包括末尾的`/`在内，哪怕有一个字符不同，也会被当作不同的url，uuid也会随之变化。

#### 3. 生成uuid

把步骤2的url填入[uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/)，即可得到uuid。原理见[uuid](#uuid)一节。

#### 4. 编写metainfo的descript.txt

也可以用[descript.txt生成页面](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=zh)，根据`homeurl`生成草稿。自己编写的话，按下面的方式编写`.ukagaka/descript.txt`。这是只含必须项目的最小示例。第一行的`//meta info`是必须的。

```txt
//meta info
type,ghost
name,示例ghost
uuid,（步骤3中生成的uuid）
sakura.name,さくら
kero.name,うにゅう
craftman,作者名
craftmanurl,https://example.com/
languages,Simplified Chinese
```

编码使用`UTF8`。其他项目见[详细说明](#metainfo的descripttxt)。

#### 5. 在ghost的descript.txt中写入url

在`ghost/master/descript.txt`中，把步骤2的url写成`metainfo`项目。应用以此为线索找到网络上的metainfo文件夹，并计算uuid。

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
```

#### 6. 包含在nar和网络更新中

把`.ukagaka`包含在ghost的nar和网络更新中。它可能会被漏掉，所以请用下面的“打包前的确认”检查。

#### 7.（使用GitHub的话）添加topic

如果ghost在GitHub上有单独的项目，并且项目中设立了metainfo文件夹，我们推荐给项目添加`ukagaka-ghost` topic，以便一些web应用能够识别到你的ghost。这里说的是GitHub仓库的topic，与[标签](#标签)不同。

#### 网络上没有存放位置的话

即使省略步骤2、3、5，也可以把`.ukagaka`包含在ghost中。但由于没有url，uuid将由ghost的descript.txt中的`homeurl`生成（若也没有`homeurl`，则由名称生成）。

### 打包前的确认

如果ghost中带有`.ukagaka`，应用即使不联网也能读取ghost的信息。通过网络更新，它也会与其他文件一起保持最新。放入图片会让ghost的发布包变大，所以`preview`中的图片和`icon.png`请尽量做小。

请确认`.ukagaka`没有被发布包或更新文件漏掉：

- `.narignore`和`.updateignore`中，是否有排除`.ukagaka`的行？像`.*`这样把以`.`开头的名称一并排除的写法也算。
- `developer_options.txt`的排除设置中，是否包含`.ukagaka`？
- 如果使用`.narinclude`和`.updateinclude`，是否已把`.ukagaka`加进去？
- 在Windows中，是否给`.ukagaka`设置了隐藏属性？SSP的“创建更新文件”不会把隐藏文件放进更新文件。
- 创建nar和更新文件（`updates2.dau`）之后，其中是否包含`.ukagaka`的内容？

这些设置文件的详细说明见[ukadoc的说明](https://ukatech.shillest.net/ukadoc-spec/descript_install.html#narignore-updateignore-narinclude-updateinclude)，ghost文件夹整体的结构见[ukadoc的“全体的构成”](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)（日文，另有机器翻译版）。

## 详细说明

### metainfo文件夹的内容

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

只有在文件夹搬迁时，才使用下面的形式：

```filetree
.ukagaka
    └── jump_to.txt
```

| 文件・文件夹 | 是否必须 | 作用 |
|---|---|---|
| `descript.txt` | 必须 | 写有ghost基础信息的文件 |
| `preview` | 可省略 | 预览图文件夹 |
| `icon.png` | 可省略 | ghost的图标图片 |
| `links` | 可省略 | 存放相关链接的文件夹，可拓展 |
| `infos` | 可省略 | 存放提供给应用的其他信息的文件夹，可拓展 |
| `jump_to.txt` | 仅搬迁时 | 指向新metainfo文件夹的文件。只在当前文件夹废弃时使用。放在网络上的文件夹中，让应用能注意到搬迁。也可以放在ghost内的`.ukagaka`中，但应用是在网络上的文件夹中确认搬迁的，所以意义不大 |

### metainfo的descript.txt

`descript.txt`文件是必须的，编码使用`UTF8`。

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

书写规则如下：

- 每行写一个项目，格式为`项目名,值`。
- 文件的第一行必须是`//meta info`。
- 任何非`://`开头的`//`直至行尾都会被视为注释，应用不应解析注释。

项目一览：

| 项目 | 是否必须 | 含义 |
|---|---|---|
| `type` | 必须 | 类型（以便日后标准拓展），必须为`ghost` |
| `name` | 必须 | ghost的名称 |
| `craftman` | 必须 | 制作者 |
| `craftmanurl` | 必须 | 制作者链接 |
| `uuid` | 必须 | ghost的识别字符串，详见[uuid](#uuid) |
| `languages` | 必须 | ghost支持的自然语言。用英文名称书写，如有多个，用`,`分隔。详见[languages的写法](#languages的写法) |
| `sakura.name` | `type`为`ghost`时必须 | 使魔`\0`的名称 |
| `kero.name` | 可省略 | 使仆`\1`的名称。考虑到ghost不一定有使仆，所以不是必须的。若有多个使仆，可以用`kero1.name`、`kero2.name`等等来区分 |
| `has_terms` | 可省略 | 是否有条款（[`terms.txt`](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)）。0为否，1为是，不写默认0 |
| `icon` | 可省略 | 图标链接。不写则默认为metainfo文件夹中的`icon.png`（若文件存在） |
| `homeurl` | 可省略 | 与ghost的descript.txt中的`homeurl`含义相同的值 |
| `uuid_base` | 可省略 | 为防止uuid碰撞，附加在url后面的字符串，详见[uuid](#uuid) |
| `tags` | 可省略 | 描述ghost特征的标签，如有多个，用`,`分隔，详见[标签](#标签) |

### languages的写法

`languages`中，用英文名称写出ghost支持的语言。名称与Unicode CLDR（国际通用的语言名称数据）使用的英文语言名称一致。有多个时，用`,`分隔。

```txt
languages,Japanese,English
```

| 语言 | 要写的值 |
|---|---|
| 日语 | `Japanese` |
| 英语 | `English` |
| 简体中文 | `Simplified Chinese` |
| 繁体中文 | `Traditional Chinese` |
| 韩语 | `Korean` |
| 德语 | `German` |
| 俄语 | `Russian` |
| 法语 | `French` |
| 西班牙语 | `Spanish` |

- 列表中没有的语言，也可以用同样形式的英文名称自由写入。
- 不区分大小写，但推荐按列表中的写法书写。

### preview

`preview`文件夹中可以存放任意数量的图片。推荐按下面的方式命名：

- 至少存放两张图片：使魔用的`sakura.png`和使仆用的`kero.png`。
- 如果想提供动态预览图，请分别命名为`sakura.apng`和`kero.apng`。
- 如果ghost有多个使仆，可以这样追加命名：`kero1.png`、`kero2.png`、`kero3.png`等等。

致应用开发者：整个`preview`文件夹的提供是可选的，其中的任何内容也都是可选的。

### links

`links`文件夹中可以存放任意数量的txt文件，用来写相关链接信息。标准中规定的文件有以下两个，均非必须：

- `mirror_repo.txt`：若ghost的文件内容不在此仓库进行更新，可以在此文件中写入镜像仓库链接。链接应该是一个GitHub仓库链接。
- `nar_release_repo.txt`：若ghost的nar文件不在此仓库进行发布，可以在此文件中写入nar发布仓库的链接。链接应该是一个GitHub仓库链接。

这些文件的内容可以是单个url，后面可以有任意数量的空行，如这样：

`nar_release_repo.txt`

```txt
https://github.com/Taromati2/package-factory


```

也可以写入更多的信息以及注释。这种情况下，文件的编码使用`UTF8`，并且任何非`://`开头的`//`直至行尾都会被视为注释，应用不应解析。

`nar_release_repo.txt`

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

这种形式中，`link`是必须的，其他项目可省略。`nar_file_name`是`nar_release_repo.txt`中的项目，在一个release中有多个nar文件时，用来告知应用应该将哪个nar文件视为ghost的nar文件。

其余的文件留给第三方进行标准拓展，日后不排除新增标准规定文件的可能性。对于不通用的第三方拓展文件，推荐在文件名中加入应用的名字或缩写，如`GCS_link.txt`。

### infos

`infos`文件夹中可以存放任意数量的txt文件，用来写应用需要的相关信息。

## 标签

可以在metainfo的descript.txt的`tags`项目中写入描述ghost特征的标签。应用可以用它来搜索、筛选和列出ghost。

### 写法

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- 用`,`分隔各个标签。每个标签前后的空白会被忽略，空标签也会被忽略。
- 标签中不能包含`,`和`//`。
- 以每个标签32个字符以内、标签数量20个以内为准。超出的部分应用可以忽略。
- 标签是作者的自我申报。

### 推荐标签

常用的标签整理在[`recommended_tags.csv`](./recommended_tags.csv)中。

- `id`列是推荐标签的ID。`ja`、`zh`、`en`列是各语言的显示名称，`aliases`列是视为同一标签的别名（用`|`分隔）。
- `category`列是分类（`rating`：年龄分级，`warning`：内容提示，`origin`：出处，`character`：角色，`mood`：氛围与世界观，`feature`：功能，`status`：状态）。
- 推荐写ID，但也可以写显示名称或别名，应用会将它们视为同一标签。
- 也可以自由写入列表中没有的标签。
- 语言、角色人数、SHIORI种类等可以从其他项目或ghost文件得知的信息，不应写成标签。

年龄分级标签（`all-ages`、`r15`、`r18`）只写一个。

- 若写了多个，应用应采用最严格的那个。
- 若一个都没写，年龄分级为“未知”，应用不得将其视为全年龄。

应用比较标签时的规则，见[面向应用开发者](#标签的处理)。

## 在ghost的descript.txt中写入的项目

推荐ghost开发者在`ghost/master/descript.txt`中写入下面的项目。这样应用可以从ghost找到metainfo文件夹，也可以在不联网的情况下计算uuid。

| 项目 | 写入的内容 |
|---|---|
| `metainfo` | 网络上的metainfo文件夹的url。ghost有metainfo文件夹时写入 |
| `githubrepo` | ghost的GitHub项目的url。与`metainfo`效果相同，也可以同时写入 |
| `homeurl` | 有`homeurl`的ghost在既不写`metainfo`也不写`githubrepo`时，直接写入。它是uuid的来源 |
| `uuid_base` | 仅当在metainfo的descript.txt中写了`uuid_base`时，在这里写入相同的值 |

```txt
//...
mousecursor.grip,./img/curs/hand_grip.cur
//
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
githubrepo,https://github.com/Taromati2/Taromati2
uuid_base,（与metainfo的descript.txt中相同的值）
```

- 只写了`githubrepo`的ghost，其metainfo文件夹会被视为位于项目默认分支的`.ukagaka`。
- 有`homeurl`的ghost，应当在descript.txt中写入`metainfo`（或`githubrepo`）或`homeurl`中的任意一个，也可以两者都写。没有`homeurl`的ghost，其uuid由名称生成，所以什么都不写也可以。
- 没有metainfo的ghost也可以通过写入这些项目来追加metainfo和uuid。
- ghost的descript.txt的字符编码和注释的处理，遵循ghost的descript.txt的规则（如`charset`）。

### 已废弃的写法

标准以前规定，metainfo的descript.txt中可以写的项目，也可以加上`metainfo.`前缀写在ghost的descript.txt中（如`metainfo.tags`、`metainfo.languages`、`metainfo.uuid_base`）。这种写法已废弃。只要把`.ukagaka`放进ghost里，就可以从metainfo的descript.txt中读取同样的信息。

- 请不要再新写。应用不必读取这些项目。
- 请把`metainfo.uuid_base`改写为`uuid_base`。

## uuid

考虑到同名ghost、或同一ghost的不同版本和不同分支可能会存在，所以uuid是必要的。应用可以通过uuid来区分实际上不同的同名ghost。

uuid可能因为metainfo文件夹的url或homeurl的追加或变更而变化，所以同一个ghost可能有多个历史uuid。

### uuid的生成

若你对uuid原理不关心，可以直接使用[uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/)生成uuid。原理如下：

```mermaid
flowchart LR
    A["确定uuidvalue"] --> B["若有uuid_base<br>则附加在后面"]
    B --> C["以UTF8编码<br>并计算MD5"]
    C --> D["base64编码"]
    D --> E["uuid"]
```

1. 确定`uuidvalue`。
   - 若ghost有metainfo文件夹，将其url作为`uuidvalue`。
   - 若ghost没有metainfo文件夹，将ghost的descript.txt中写的homeurl作为`uuidvalue`。
   - 若ghost也没有homeurl，将其名称作为`uuidvalue`。
2. 若ghost有`uuid_base`，将其内容附加在`uuidvalue`后。
3. 将`uuidvalue`以`UTF8`编码并且末尾无换行，然后计算其md5哈希值，并对得到的二进制结果进行base64编码。

如`https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/`所生成的uuid为`R5dVNluBvKjtQqjP0dAuoA==`。

### 不联网计算uuid

ghost应当自身携带足够的信息，使应用可以在不联网的前提下计算出其uuid。为此：

- 若ghost有metainfo文件夹，应当在ghost的descript.txt的`metainfo`中记录其url。
- 若ghost没有metainfo文件夹但有`homeurl`，应当把`homeurl`直接写在ghost的descript.txt中。
- 若metainfo的descript.txt中有`uuid_base`，应当在ghost的descript.txt中也以`uuid_base`的形式记录。

### 局限

uuid能保护已有homeurl的ghost不被混淆或顶替，但无法保护历史中没有homeurl的ghost不被顶替。

## 面向应用开发者

这是写给开发读取metainfo的应用的人的规则汇总。

### 读取哪个metainfo

ghost内的`.ukagaka`，是与网络上的`.ukagaka`内容相同的副本。根据应用的种类，优先读取的一方不同。

| 应用的种类 | 优先读取 | 另一方 |
|---|---|---|
| 在用户本地运行的应用（ghost管理工具等） | ghost内的`.ukagaka` | 网络上的`.ukagaka` |
| web服务（ghost介绍网站等） | 网络上的`.ukagaka` | ghost内的`.ukagaka` |

- 找不到优先读取的一方时，可以使用另一方。
- 网络上的metainfo文件夹，可以通过ghost的descript.txt中的`metainfo`（或`githubrepo`）找到。只写了`githubrepo`时，视为metainfo文件夹位于项目默认分支的`.ukagaka`。
- `jump_to.txt`会放在网络上的metainfo文件夹中。ghost内的`.ukagaka`中也可以有它，但搬迁的确认是在网络上的metainfo文件夹中进行的。
- 整个`preview`文件夹的提供是可选的，其中的任何内容也都是可选的。

### 项目的采用顺序

同样内容的项目写在多处时，按以下顺序采用：

1. metainfo的descript.txt中的`<项目名>`
2. ghost的descript.txt中的`<项目名>`（仅限`name`、`sakura.name`、`kero.name`、`craftman`、`craftmanurl`、`homeurl`等ghost的descript.txt中原本就有且含义相同的项目）

`icon`的含义不同：在ghost的descript.txt中是任务栏托盘图标文件，在metainfo中是图片链接。不得用ghost的`icon`代替metainfo的`icon`。

### languages的处理

- 比较值时，去除前后空白，不区分英文字母大小写。
- SSP的语言列表中的`Chinese-Simplified`和`Chinese-Traditional`，可以作为别名接受。分别视为与`Simplified Chinese`和`Traditional Chinese`相同的语言。
- 列表中没有的值，按原样处理。
- 根据语言代码（如`ja`、`zh-Hans`）生成名称时，浏览器的`Intl.DisplayNames`以英文返回的名称，与上面列表中的值一致。

### 标签的处理

- 比较标签时，去除前后空白，以NFKC进行规范化，不区分英文字母大小写以及平假名与片假名。在此基础上，推荐标签的显示名称和别名应视为与其ID相同的标签。
- 推荐标签可以按照用户的语言显示对应的显示名称，其他标签按原样显示。
- 应用自行添加的标签（如管理员添加的标签）应与作者写入的标签区分显示。

### uuid校验

- 应用应当在捕获到或接收到新的ghost时，对其uuid进行校验以检查信息合法性，避免任何混淆不同ghost的可能。
- 校验时，访问网络上的metainfo文件夹并检查是否有`jump_to.txt`文件。若有，则应用需要更新此ghost的metainfo文件夹的url和其uuid。
- 考虑到uuid可能因为metainfo文件夹地址的变更而变化，同一个ghost可能有多个历史uuid。
- 应用在构建与特定ghost相关的请求和逻辑时，不应使用uuid来区分ghost，而是应当包含metainfo文件夹的url，以便uuid校验可以以最新的信息为准。
- 允许应用缓存ghost过去的uuid来实现快速匹配，但应当在匹配失败时更新缓存内容。
- 若校验失败，应用应当拒绝此ghost的相关注册。

**重要：** 没有metainfo文件夹地址的ghost，不应和同名的有metainfo文件夹地址的ghost视为同一个ghost，直到其通过homeurl或`metainfo`项目指定了metainfo文件夹地址。向已存在的ghost追加uuid的方法，详见[在ghost的descript.txt中写入的项目](#在ghost的descripttxt中写入的项目)。
