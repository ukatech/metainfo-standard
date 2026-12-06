[![English](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/United-Kingdom.png)](./README_EN)
[![简体中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/China.png)](./README_CN)
[![繁體中文](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Taiwan.png)](./README_TW)
[![日本語](https://raw.githubusercontent.com/gosquared/flags/master/flags/flags/shiny/48/Japan.png)](./README_JA)

________

# Use the metainfo standard with Ukagaka

## What is metainfo?

metainfo is a standard for writing down the "business card" information of a ghost in a fixed format. It holds the ghost's name, author, preview images, tags that describe its features, and so on. Web sites that introduce ghosts and tools that manage the ghosts on your computer (this document calls them "apps") can read it and handle the ghost's information correctly.

metainfo itself is a folder named `.ukagaka` (called the "metainfo folder" below). It contains a `descript.txt` with the information, and other files such as images if needed.

We recommend placing the same metainfo folder in two places:

- Inside the ghost itself, by including it in the ghost's distribution (the NAR) and in its network update
- Online, on GitHub or a similar service

![The ghost author creates the .ukagaka folder, includes it in the NAR and network update so that it sits inside the ghost, and also publishes it online, for example on GitHub. Apps on the user's PC (ghost managers, etc.) read the .ukagaka inside the ghost, and web services (ghost introduction sites, etc.) read the .ukagaka online.](./images/placement-en.svg)

## Why use metainfo?

Take GCS ([Ghost Captor Sakura](http://buynowforsale.shillest.net/ghosts/)) as an example. To choose the preview image of your ghost in the current GCS, you have to put one or two apng files in `shell/master` that users will never use. This clutters the project and mixes files with different purposes, which makes the project harder to maintain. Also, the link that GCS provides can only point to the author's home page, and you cannot change it.

metainfo was created to solve these problems.

## How to read this document

| You are | Read |
|---|---|
| A ghost author who only wants to write tags | [For those who only want to write tags](#for-those-who-only-want-to-write-tags) |
| A ghost author who wants to try metainfo | [Quick guide](#quick-guide) |
| Looking for the details of files and fields | [Detailed reference](#detailed-reference) |
| Wondering what a UUID is | [UUID](#uuid) |
| Building an app that reads metainfo | [For application developers](#for-application-developers) |

### Terms

- The ghost's descript.txt: `ghost/master/descript.txt` in the ghost folder. The file where the ghost writes its settings.
- The metainfo descript.txt: `.ukagaka/descript.txt`. It has the same name but is a different file from the ghost's descript.txt. This document keeps the two apart to the end.
- URL: An address on the internet.
- UUID: An identifying string used to tell ghosts apart.
- NAR: The file in which a ghost is packaged for distribution.
- Network update: A mechanism that uses files on the internet to bring an installed ghost up to date.

## For those who only want to write tags

To write tags, all you need is one file: `.ukagaka/descript.txt`. Images and an online location are not required.

If you know the ghost's `homeurl`, [the descript.txt maker](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=en) is the easy way. Enter the `homeurl` and it reads `ghost/master/descript.txt` and makes a draft of `.ukagaka/descript.txt`. You can choose tags there too. Some servers cannot be read; in that case, paste the contents of `ghost/master/descript.txt`.

To write it yourself, follow these steps.

1. Create a `.ukagaka` folder directly inside the ghost folder, and create `descript.txt` in it.
2. Write it as follows. The `tags` line holds the tags, and the other lines are required fields.

   ```txt
   //meta info
   type,ghost
   name,Sample Ghost
   uuid,(the UUID made in step 3)
   sakura.name,Sakura
   kero.name,Unyuu
   craftman,Author name
   craftmanurl,https://example.com/
   languages,English
   tags,original,female,r15,ほのぼの
   ```

3. Enter the `homeurl` from the ghost's descript.txt in the first box of [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) to make the UUID, and write it on the `uuid` line. If there is no `homeurl`, enter the ghost's name.
4. Include `.ukagaka` in the ghost's NAR and network update. See [Checks before bundling](#checks-before-bundling) to confirm that it is included.

If you write recommended tags, apps may display them with the name in the user's language. How to write tags and the recommended tags are in [Tags](#tags). Write only one age rating tag (`all-ages`, `r15` or `r18`).

If you later decide on an online location and start using the URL of the metainfo folder, the UUID changes. In that case, follow the steps in the [Quick guide](#quick-guide) and make the UUID again.

## Quick guide

This is the flow for a ghost author to prepare metainfo and distribute it.

### What you will end up with

```filetree
(ghost folder)
    ├── ghost
    ├── shell
    └── .ukagaka               ← create this
        ├── descript.txt
        ├── preview
        │   ├── sakura.png
        │   └── kero.png
        └── icon.png
```

`preview` and `icon.png` are optional. Only `descript.txt` is required.

### Steps

#### 1. Create `.ukagaka`

Create a folder named `.ukagaka` directly inside the ghost folder (at the same level as `ghost` and `shell`).

#### 2. Decide where to put it online

If your ghost has a project on GitHub, put the same `.ukagaka` folder in the root of the project's default branch. For example, for `https://github.com/Taromati2/Taromati2` it is `https://github.com/Taromati2/Taromati2/tree/master/.ukagaka` (when `master` is the default branch). If you do not use GitHub, a cloud storage folder is also fine.

The URL of this location becomes the URL of the metainfo folder. On GitHub, write it in the form `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/`. If even one character differs, including the trailing `/`, it is treated as a different URL and the UUID changes.

#### 3. Make the UUID

Enter the URL from step 2 into [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/) to get the UUID. How it works is explained in the [UUID](#uuid) section.

#### 4. Write the metainfo descript.txt

You can also make a draft from the `homeurl` with [the descript.txt maker](https://ukatech.shillest.net/metainfo-standard/descript-maker/?lang=en). To write it yourself, write `.ukagaka/descript.txt` as follows. This is a minimal example with only the required fields. The first line, `//meta info`, is required.

```txt
//meta info
type,ghost
name,Sample Ghost
uuid,(the UUID made in step 3)
sakura.name,Sakura
kero.name,Unyuu
craftman,Author name
craftmanurl,https://example.com/
languages,English
```

Use `UTF8` as the encoding. The other fields are described in the [detailed reference](#metainfo-descripttxt).

#### 5. Write the URL in the ghost's descript.txt

In `ghost/master/descript.txt`, write the URL from step 2 as the `metainfo` field. Apps use it to find the metainfo folder online and to compute the UUID. If you do not write it, apps compute the UUID from the `homeurl` (or from the name), which does not match the UUID from step 3.

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
```

#### 6. Include it in the NAR and the network update

Include `.ukagaka` in the ghost's NAR and network update. It may be left out, so confirm it with "Checks before bundling" below.

#### 7. (If you use GitHub) Add the topic

If your ghost has its own project on GitHub and the project holds the metainfo folder, we recommend adding the `ukagaka-ghost` topic to the project so that some web apps can find your ghost. This is the topic attached to a GitHub repository, and is different from the [tags](#tags).

#### If there is no online location

You can still include `.ukagaka` in the ghost without steps 2, 3 and 5. Since there is no URL, the UUID is made from the `homeurl` in the ghost's descript.txt (or from the name if there is no `homeurl` either). A ghost that has a `homeurl` writes it in the ghost's descript.txt.

### Checks before bundling

If `.ukagaka` is inside the ghost, apps can read the ghost's information even without a network connection. It also stays up to date through the network update, together with the other files. Images make the ghost's distribution larger, so keep the images in `preview` and `icon.png` as small as you can.

Make sure `.ukagaka` is not left out of the distribution or the update files:

- Do `.narignore` and `.updateignore` contain a line that excludes `.ukagaka`? A pattern that excludes every name starting with `.`, such as `.*`, counts too.
- Does the exclusion setting in `developer_options.txt` include `.ukagaka`?
- If you use `.narinclude` and `.updateinclude`, have you added `.ukagaka` to them?
- Have you set the hidden attribute on `.ukagaka` in Windows? SSP's "create update files" does not put hidden files in the update files.
- After creating the NAR and the update file (`updates2.dau`), does it contain the contents of `.ukagaka`?

Details of these settings files are in [the ukadoc description](https://ukatech.shillest.net/ukadoc-spec/descript_install.html#narignore-updateignore-narinclude-updateinclude), and the structure of the whole ghost folder is in [ukadoc's "Overall structure"](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html) (in Japanese, with machine-translated versions).

## Detailed reference

### Contents of the metainfo folder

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

Only when the folder has moved, use this form:

```filetree
.ukagaka
    └── jump_to.txt
```

| File / folder | Required? | Purpose |
|---|---|---|
| `descript.txt` | Required | The file holding the ghost's basic information |
| `preview` | Optional | Folder of preview images |
| `icon.png` | Optional | The ghost's icon image |
| `links` | Optional | Folder for related links. Extensible |
| `infos` | Optional | Folder for additional information for apps. Extensible |
| `jump_to.txt` | Only when moved | A file that points to the new metainfo folder. Use it only when the current folder is no longer in use. Place it in the online folder so that apps can notice the move. It may also be placed in the `.ukagaka` inside the ghost, but apps check for a move in the online folder, so this has little meaning |

### metainfo descript.txt

`descript.txt` is a mandatory file. Use `UTF8` as the encoding.

```txt
//meta info
type,ghost
name,悪役令嬢クローディア
uuid,tROxKgTVD9nx/bbZidTz2Q==
sakura.name,Claudia
kero.name,Anthony
has_terms,0
homeurl,https://ponadocs.shillest.net/claudia/
craftman,ponapalt&claudia
craftmanurl,https://ponadocs.shillest.net/claudia/
languages,Japanese
tags,all-ages,original,female,male,comedy,work-support,timer,悪役令嬢,Claude Code
```

The rules for writing it are as follows.

- Write one field per line, in the form `field,value`.
- The first line of the file must be `//meta info`. It is required.
- Anything from a `//` that is not part of `://` to the end of the line is treated as a comment. Apps should not parse comments.

The list of fields:

| Field | Required? | Meaning |
|---|---|---|
| `type` | Required | Type. Included for later expansion of the standard. Must be `ghost` |
| `name` | Required | Name of the ghost |
| `craftman` | Required | Author |
| `craftmanurl` | Required | Link to the author |
| `uuid` | Required | Identifying string of the ghost. See [UUID](#uuid) |
| `languages` | Required | Natural languages the ghost supports. Write them by their English names, separated with `,` if there are several. See [How to write languages](#how-to-write-languages) |
| `sakura.name` | Required when `type` is `ghost` | Name of the main character (`\0`) |
| `kero.name` | Optional | Name of the companion character (`\1`). Not required, since some ghosts have no companion. If there are several, write `kero1.name`, `kero2.name`, etc. to tell them apart |
| `has_terms` | Optional | Whether there are terms of use ([`terms.txt`](https://ukatech.shillest.net/ukadoc-spec/manual_directory.html)). `0` for no, `1` for yes. `0` if not written |
| `icon` | Optional | Link to the icon image. If not written, `icon.png` in the metainfo folder is used (if the file exists) |
| `homeurl` | Optional | A value with the same meaning as `homeurl` in the ghost's descript.txt |
| `uuid_base` | Optional | A string added after the URL so that UUIDs do not collide. See [UUID](#uuid) |
| `tags` | Optional | Tags describing the ghost. Separate with `,` if there are several. See [Tags](#tags) |

### How to write languages

In `languages`, write the languages the ghost supports by their English names. Use the English language names of Unicode CLDR (an international dataset of language names). Separate several languages with `,`.

```txt
languages,Japanese,English
```

| Language | Value to write |
|---|---|
| Japanese | `Japanese` |
| English | `English` |
| Simplified Chinese | `Simplified Chinese` |
| Traditional Chinese | `Traditional Chinese` |
| Korean | `Korean` |
| German | `German` |
| Russian | `Russian` |
| French | `French` |
| Spanish | `Spanish` |

- You may freely write a language that is not in the list, using its English name in the same form.
- Upper and lower case are not distinguished, but we recommend writing the names as in the list.

### preview

You can put any number of images in the `preview` folder. We recommend naming them as follows.

- Put at least two images: `sakura.png` for the main character and `kero.png` for the companion.
- To provide animated previews, use the names `sakura.apng` and `kero.apng`.
- If the ghost has more than one companion, add files named `kero1.png`, `kero2.png`, `kero3.png`, etc.

A note for app developers: the `preview` folder itself is optional, and so is everything in it.

### links

In the `links` folder you can put any number of txt files that hold related link information. The standard defines the following two files. Neither is required.

- `mirror_repo.txt`: If the contents of your ghost files are not updated in this repository, write a link to the mirror repository here. The link should be a GitHub repository link.
- `nar_release_repo.txt`: If your ghost's NAR is not released in this repository, write a link to the repository that releases the NAR here. The link should be a GitHub repository link.

These files can hold just a single URL, like this. Any number of blank lines may follow it.

`nar_release_repo.txt`

```txt
https://github.com/Taromati2/package-factory


```

You can also write more information and comments. In that case, use `UTF8` as the encoding of the file. Anything from a `//` that is not part of `://` to the end of the line is treated as a comment, and apps should not parse it.

`nar_release_repo.txt`

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

In this form, `link` is required and the other fields are optional. `nar_file_name` is a field of `nar_release_repo.txt`. When a release of the repository has more than one NAR, it tells the app which one to treat as the ghost's NAR.

Other files are left to third parties to define as extensions. New files may also be added to the standard in the future. For third-party extensions that are not general-purpose, we recommend including the name or abbreviation of the app in the file name (e.g. `GCS_link.txt`).

### infos

In the `infos` folder you can put as many txt files as you need to hold information for apps.

## Tags

You can write tags that describe your ghost in the `tags` field of the metainfo descript.txt. Apps can use them to search, filter and list ghosts.

### Format

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- Separate tags with `,`. Whitespace around each tag is ignored, and so are empty tags.
- A tag cannot contain `,` or `//`.
- As a guideline, a tag should be at most 32 characters long, and there should be at most 20 tags. Apps may ignore anything beyond that.
- Tags are declared by the author.

### Recommended tags

Commonly useful tags are listed in [`recommended_tags.csv`](./recommended_tags.csv).

- The `id` column is the ID of the recommended tag. The `ja`, `zh` and `en` columns are its display names in each language, and the `aliases` column lists other names treated as the same tag (separated by `|`).
- The `category` column is its category (`rating`: age rating, `warning`: content warning, `origin`: origin, `character`: characters, `mood`: mood and setting, `feature`: features, `status`: status).
- We recommend writing the ID, but you may write a display name or an alias instead. Apps treat them as the same tag.
- You may freely write tags that are not in the list.
- Do not use tags for things that other fields or the ghost's files already tell, such as languages, the number of characters, or the type of SHIORI.

Write only one age rating tag (`all-ages`, `r15` or `r18`).

- If more than one is written, apps use the strictest one.
- If none is written, the age rating is "unknown". Apps must not treat it as all ages.

The rules that apps follow when comparing tags are in [For application developers](#handling-tags).

## Fields to write in the ghost descript.txt

We recommend that ghost developers write one line in `ghost/master/descript.txt`: the field that the UUID is made from. This lets apps compute the UUID without a network connection and get from the ghost to the metainfo folder. This one line is the minimum.

| State of the ghost | Field to write |
|---|---|
| The metainfo folder is online | `metainfo` (the URL of the online metainfo folder) or `githubrepo` (the URL of the ghost's GitHub project). It is the source of the UUID and takes priority over `homeurl` |
| No metainfo folder, but the ghost has a `homeurl` | `homeurl`. It is the field used by network update, so it is usually already there. It is the source of the UUID |
| Neither | Nothing needs to be written. The UUID is made from the name |

Only if you wrote `uuid_base` in the metainfo descript.txt, write the same value in the ghost's descript.txt as `uuid_base` too. It is appended to the source of the UUID, so without it the UUID will not match.

Here is an example from Claudia. The ghost has a metainfo folder, so it writes `metainfo` and `githubrepo`.

```txt
//...
craftmanurl,https://ponadocs.shillest.net/claudia/

metainfo,https://ponadocs.shillest.net/claudia/.ukagaka/
githubrepo,https://github.com/ponapalt/claudia
```

- You may write both `metainfo` and `githubrepo`. When both are present, `metainfo` is used first.
- A ghost with only `githubrepo` is treated as having its metainfo folder in `.ukagaka` on the project's default branch.
- A ghost without metainfo can also add metainfo and a UUID by writing `metainfo` or `githubrepo`.
- The encoding and comments of the ghost's descript.txt follow the rules of the ghost's descript.txt (such as `charset`).

### Deprecated way of writing

The standard used to say that fields of the metainfo descript.txt could also be written in the ghost's descript.txt with the prefix `metainfo.` (such as `metainfo.tags`, `metainfo.languages` and `metainfo.uuid_base`). This way of writing is deprecated. If `.ukagaka` is placed inside the ghost, the same information can be read from the metainfo descript.txt.

- Do not write them anew. Apps do not have to read these fields.
- Rewrite `metainfo.uuid_base` as `uuid_base`.

## UUID

A UUID is necessary because several ghosts may share a name, and the same ghost may have different versions or branches. Apps can use the UUID to tell apart ghosts that have the same name but are actually different.

A UUID may change when the URL of the metainfo folder or the homeurl is added or modified. For that reason, a single ghost may have multiple historical UUIDs.

### How to make a UUID

If you are not interested in how it works, you can make a UUID with [uuid-genner](https://ukatech.shillest.net/metainfo-standard/uuid-genner/). This is how it works:

![How to make a UUID: decide uuidvalue, append uuid_base if there is one, encode as UTF8 and take the MD5, then base64 it to get the UUID.](./images/uuid-en.svg)

1. Decide the `uuidvalue`.
   - If the ghost has a metainfo folder, use its URL as the `uuidvalue`.
   - If it does not have a metainfo folder, use the homeurl written in the ghost's descript.txt as the `uuidvalue`.
   - If it does not have a homeurl either, use the ghost's name as the `uuidvalue`.
2. If the ghost has `uuid_base`, append its contents after the `uuidvalue`.
3. Encode the `uuidvalue` in `UTF8` without a newline at the end, compute its MD5 hash, and base64-encode the resulting binary.

For instance, the UUID made from `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` is `R5dVNluBvKjtQqjP0dAuoA==`.

### Computing the UUID without a network connection

A ghost should carry enough information for an app to compute its UUID without a network connection. To this end:

- If the ghost has a metainfo folder, write its URL in the `metainfo` (or `githubrepo`) field of the ghost's descript.txt.
- If the ghost has no metainfo folder but has a `homeurl`, write the `homeurl` directly in the ghost's descript.txt.
- If the metainfo descript.txt has `uuid_base`, write it also in the ghost's descript.txt as `uuid_base`.

### Limitations

The UUID protects ghosts that already have a homeurl from being confused with or impersonated by other ghosts. It cannot protect ghosts that had no homeurl in the past from being impersonated.

## For application developers

This is a summary of the rules for those who build apps that read metainfo.

### Which metainfo to read

The `.ukagaka` inside the ghost is a copy of the same content as the `.ukagaka` online. Which one to read first depends on the kind of app.

| Kind of app | Read first | The other |
|---|---|---|
| Apps running on the user's PC (ghost managers, etc.) | `.ukagaka` inside the ghost | `.ukagaka` online |
| Web services (ghost introduction sites, etc.) | `.ukagaka` online | `.ukagaka` inside the ghost |

- If the one to read first cannot be found, you may use the other.
- The online metainfo folder can be found from `metainfo` (or `githubrepo`) in the ghost's descript.txt. When only `githubrepo` is written, treat the metainfo folder as being in `.ukagaka` on the project's default branch.
- `jump_to.txt` is placed in the online metainfo folder. It may also be present in the `.ukagaka` inside the ghost, but the check for a move is done in the online metainfo folder.
- The `preview` folder itself is optional, and so is everything in it.

### Adopting fields

If the same kind of information is written in more than one place, adopt it in this order:

1. `<field>` in the metainfo descript.txt
2. `<field>` in the ghost's descript.txt (only for fields that the ghost's descript.txt already has with the same meaning, such as `name`, `sakura.name`, `kero.name`, `craftman`, `craftmanurl` and `homeurl`)

`icon` means different things. In the ghost's descript.txt it is the task tray icon file, and in metainfo it is a link to an image. The ghost's `icon` must not be used in place of the metainfo `icon`.

### Handling languages

- When comparing values, strip surrounding whitespace and ignore the difference between upper and lower case letters.
- `Chinese-Simplified` and `Chinese-Traditional`, which appear in SSP's language list, may be accepted as aliases. Treat them as the same languages as `Simplified Chinese` and `Traditional Chinese`.
- Treat a value that is not in the list as written.
- When making a name from a language code (such as `ja` or `zh-Hans`), the names that the browser's `Intl.DisplayNames` returns in English match the values in the list above.

### Handling tags

- When comparing tags, strip surrounding whitespace, normalize with NFKC, and ignore the difference between upper and lower case letters and between hiragana and katakana. Then treat the display names and aliases of a recommended tag as the same tag as its ID.
- Recommended tags may be shown with the display name in the user's language. Other tags are shown as written.
- Tags that an app adds by itself (such as tags added by administrators) should be shown separately from the tags written by the author.

### UUID verification

- Apps should validate the UUID of a new ghost upon capture or receipt, to check that the information is valid and to avoid confusing different ghosts.
- To verify, access the online metainfo folder and check whether a `jump_to.txt` file exists. If it does, the app needs to update the URL of this ghost's metainfo folder and its UUID.
- Since a UUID may change when the address of the metainfo folder changes, a single ghost may have multiple historical UUIDs.
- Apps should not use the UUID to differentiate between ghosts when building ghost-related requests and logic. Instead, they should include the URL of the metainfo folder, so that UUID verification can be based on the most recent information.
- Apps may cache past UUIDs of a ghost for quick matching, but should update the cache if the match fails.
- If the verification fails, the app should reject the registration of the ghost.

**Important:** A ghost without a metainfo folder address should not be considered the same as a ghost of the same name with a metainfo folder address, until it specifies a metainfo folder address through the homeurl or the `metainfo` field. For how to add a UUID to an existing ghost, see [Fields to write in the ghost descript.txt](#fields-to-write-in-the-ghost-descripttxt).
