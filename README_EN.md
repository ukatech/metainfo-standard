# Use the metainfo standard with Ukagaka

## What is metainfo?

metainfo is an extensible standard for describing ukagaka. It contains the basic information that web applications need.

## Why use metainfo?

Take GCS ([Ghost Captor Sakura](http://buynowforsale.shillest.net/ghosts/)) as an example.  
Consider the information structure that the current version of GCS requires. To customize the preview image of your ghost in GCS, you need to put one or two apng files in `shell/master` that users will never use.  
This not only clutters the project layout, but also mixes files with different purposes, which makes the project harder to maintain.  
Also, the link provided by the current version of GCS can only point to the author's home page and cannot be customized.  
metainfo was created to solve these problems.

## Structure of metainfo

### Storage location

We recommend storing the metainfo folder in a cloud storage directory outside the local ghost folder, so that it stays up to date and does not take up the user's local storage space.  
If your ghost has its own project on github, we recommend storing the metainfo folder in the root of the default branch of the project.  
For example, in `https://github.com/Taromati2/Taromati2`, the metainfo folder should be stored in `https://github.com/Taromati2/Taromati2/tree/master/.ukagaka` according to the standard (where `master` is the default branch).

### GitHub topic

If your ghost has its own project on GitHub and a metainfo folder, we recommend adding the `ukagaka-ghost` topic to the project so that some web applications can recognize your ghost.  
(This is about the topic attached to a GitHub repository, and is different from the [tags](#tags) below.)

### File structure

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

or

```filetree
/.ukagaka
    └── jump_to.txt
```

#### File descriptions  

- `descript.txt`: The ghost's description file, used to provide basic information to web applications  
- `preview`: The ghost's preview folder, used to provide preview images to web applications (optional)  
- `icon.png`: The ghost's icon file, used to provide an icon to web applications (optional)  
- `links`: The ghost's links folder, used to provide extensible related link information to web applications (optional)  
- `infos`: The ghost's information folder, used to provide extensible additional information to web applications (optional)  
- `jump_to.txt`: A file that redirects to a new metainfo folder (used only when the current folder is no longer in use)

#### File contents

##### `preview`

You can store any number of png files in the `preview` folder, but we recommend that you store at least two png files, named `sakura.png` and `kero.png` respectively.  
If you want to provide animated previews, you can store them in the `preview` folder as `sakura.apng` and `kero.apng` respectively.  
If your ghost has more than one kero, you can add files named like this: `kero1.png`, `kero2.png`, `kero3.png`, etc.

Web application developers should note that the entire `preview` folder is optional, and so is everything in it.

##### `descript.txt`

The `descript.txt` file is mandatory. It should be `UTF8` encoded and follow this format.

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

Anything from a `//` that is not part of `://` to the end of the line is treated as a comment and should not be parsed.  
The file must begin with `//meta info`.

The following fields are required:

`type`: Type, must be `ghost` (Included for later expansion of the standard)  
`name`: Name  
`craftman`: Author  
`craftmanurl`: Link to the author  
`uuid`: Unique identifier, see [UUID standard](#uuid) for details  
`languages`: The natural languages supported by ghost, separated by `,` if there are more than one  

When `type` is `ghost`, the following fields are also required:

`sakura.name`: The name of the sakura character `\0`.  
`kero.name` is optional, since not all ghosts have companion characters.  
`kero.name`: The name of the kero character `\1` (if there are multiple keros, they can be distinguished with `kero1.name`, `kero2.name`, etc.)  

The following fields are optional:

`has_terms`: Whether or not there are terms of use ([`terms.txt`](https://ssp.shillest.net/ukadoc/manual/manual_directory.html)) (0 for no, 1 for yes; default is 0 if not specified)  
`icon`: Icon link (If not specified, defaults to `icon.png` in the metainfo folder (if the file exists))  
`uuid_base`: uuid base for preventing uuid collisions (see [UUID standard](#uuid) for details)  
`tags`: Tags describing the ghost, separated by `,` if there are more than one (see [Tags](#tags) for details)

##### `links`

In the `links` folder you can store as many txt files as you like to hold related link information. The standard defines the following files (none of them is required):

- `mirror_repo.txt`: If the contents of your ghost files are not updated in this repository, you can write a link to your mirror repository in this file.  
  The link should be a github repository link.  
- `nar_release_repo.txt`: If your ghost's nar files are not released in this repository, you can write a link to your nar release repository in this file.  
  The link should be a github repository link.

Each of the above files can contain just a single URL, optionally followed by blank lines, like this:  

**nar_release_repo.txt**

```txt
https://github.com/Taromati2/package-factory


```

It can also be more complex, with more information and comments.  
In this case, the file should be `UTF8` encoded, and anything from a `//` that is not part of `://` to the end of the line is considered a comment and should not be parsed.  

**nar_release_repo.txt**

```txt
//a info file to tell the web app where to find the nar release repo
link, https://github.com/Taromati2/package-factory
nar_file_name, Taromati2.nar  //the nar file name

```

In this case, the `link` field is required and the other fields are optional.  
The `nar_file_name` field is used in `nar_release_repo.txt` to tell the web application which nar file in the release of the repo should be considered as the ghost's nar file, which is useful when a release has more than one nar file.  

Other files are left to third parties to define as extensions. New files may also be added to the standard in the future.  
Third-party extension files that are not general-purpose should include the name or abbreviation of the web application in the file name, e.g. `GCS_link.txt`.

##### `infos`

In the `infos` folder you can store as many txt files as you need to hold information for web applications.  

## Tags

You can write tags describing your ghost in the `tags` field of the metainfo `descript.txt`.  
Web applications can use them to search, filter and list ghosts.  
A ghost without a metainfo folder can also write them as `metainfo.tags` in `ghost/descript.txt` (see [Writing metainfo fields in ghost/descript.txt](#writing-metainfo-fields-in-ghostdescripttxt)).  

### Format

```txt
tags,original,female,r15,ミニゲーム,ほのぼの
```

- Separate tags with `,`. Whitespace around each tag is ignored, and so are empty tags.
- A tag cannot contain `,` or `//`.
- As a guideline, a tag should be at most 32 characters long, and there should be at most 20 tags. Applications may ignore anything beyond that.
- Tags are declared by the author.

### Recommended tags

Commonly useful tags are listed in [`recommended_tags.csv`](./recommended_tags.csv).

- The `id` column is the ID of the recommended tag. The `ja`, `zh` and `en` columns are its display names in each language, and the `aliases` column lists other names treated as the same tag (separated by `|`).
- The `category` column is its category (`rating`: age rating, `warning`: content warning, `origin`: origin, `character`: characters, `mood`: mood and setting, `feature`: features, `status`: status).
- Writing the ID is recommended, but you may write a display name or an alias instead. Applications treat them as the same tag.
- You may freely write tags that are not in the list.
- Do not use tags for things that other fields or the ghost's files already tell, such as languages, the number of characters, or the type of SHIORI.

Write only one age rating tag (`all-ages`, `r15` or `r18`).

- If more than one is written, applications use the strictest one.
- If none is written, the age rating is "unknown". Applications must not treat it as all ages.

### Rules for web applications

- When comparing tags, strip surrounding whitespace, normalize with NFKC, and ignore the difference between upper and lower case letters and between hiragana and katakana. Then treat the display names and aliases of a recommended tag as the same tag as its ID.
- Recommended tags may be shown with the display name in the user's language. Other tags are shown as written.
- Tags that an application adds by itself (such as tags added by administrators) should be shown separately from the tags written by the author.

## Directing to the metainfo folder via ghost

Ghost developers are encouraged to write a `metainfo` field in `ghost/descript.txt` followed by the url to the metainfo folder so that specific applications can find the metainfo folder from the ghost.  
You can also write the `githubrepo` field in `ghost/descript.txt` followed by the url of the github project, which has the same effect for web applications. Both fields can be written together.  
Example:

```txt
//...
mousecursor.grip,./img/curs/hand_grip.cur
//
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
githubrepo,https://github.com/Taromati2/Taromati2
```

A ghost without metainfo can add metainfo and a uuid in this way.

### Writing metainfo fields in ghost/descript.txt

Any field that can be written in the metainfo `descript.txt` can also be written in `ghost/descript.txt` with the prefix `metainfo.`.  
This includes fields that the ghost's `descript.txt` does not have (such as `tags`, `languages` and `uuid_base`). It can be used even by a ghost without a metainfo folder.  
Example:

```txt
//...
metainfo,https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/
metainfo.tags,original,female,ほのぼの
metainfo.languages,Simplified Chinese
```

- The `metainfo` field without a prefix is the URL of the metainfo folder, as before. It is different from the fields starting with `metainfo.`.
- If the same field is written in more than one place, applications use the first one found in this order:
  1. `<field>` in the `descript.txt` of the metainfo folder
  2. `metainfo.<field>` in `ghost/descript.txt`
  3. `<field>` in `ghost/descript.txt` (only for fields that the ghost's `descript.txt` already has with the same meaning, such as `name`, `sakura.name`, `kero.name`, `craftman`, `craftmanurl` and `homeurl`)
- `icon` means different things: in the ghost's `descript.txt` it is the task tray icon file, and in metainfo it is a link to an image. The ghost's `icon` must not be used in place of the metainfo `icon`. `metainfo.icon` can be used.
- The encoding and comments of `ghost/descript.txt` follow the rules of the ghost's `descript.txt` (such as `charset`). Do not write `//` in the middle of a value.

## uuid

Considering that different versions of the same ghost or different branches of the same ghost may exist, uuid is necessary.  
Web applications can use uuid to distinguish between different ghosts with the same name.  

Given that a UUID may change due to the addition or modification of a metainfo folder address or home URL, a single ghost may have multiple historical UUIDs.  

### UUID Generation

If you don't care how UUIDs are generated, you can use [uuid-genner](https://ukatech.github.io/metainfo-standard/uuid-genner/) to generate a UUID directly. The steps to generate a UUID are as follows:  

1. If the ghost has a metainfo folder, use its URL as the `uuidvalue`.  
  If the ghost does not have a metainfo folder, use its home URL as the `uuidvalue`.  
  If the ghost does not have a home URL, use its name as the `uuidvalue`.  
2. If the ghost has a `uuid_base` field, append its contents to the existing `uuidvalue`.  
3. Encode the `uuidvalue` in `UTF8` without adding newlines at the end, then compute its MD5 hash and base64 encode the resulting binary.  

For instance, the UUID generated from `https://raw.githubusercontent.com/Taromati2/Taromati2/master/.ukagaka/` is `R5dVNluBvKjtQqjP0dAuoA==`.  

### Computing the UUID Locally

A ghost should carry sufficient information to allow an application to compute its UUID without needing a network connection. To this end:  

- If the ghost has a metainfo folder, its URL should be recorded in its `descript.txt`.  
- If the ghost's metainfo has a `uuid_base` field, it should be recorded in its `descript.txt` as `metainfo.uuid_base` (applications should also accept the older form `uuid_base`).  

### UUID Verification

Web applications should validate the UUID of a new ghost upon capture or receipt to check that the information is valid and to avoid confusing different ghosts. To verify the UUID, the application should:  

- Access the metainfo folder and check for a `jump_to.txt` file.  
- If such a file exists, the application needs to update the URL of this ghost's metainfo folder and its UUID.  

Given that a UUID may change due to changes in the metainfo folder address, a single ghost may have multiple historical UUIDs. Applications should not use the UUID to differentiate between ghosts when building ghost-related requests and logic. Instead, they should include the URL of the metainfo folder so that UUID verification can be based on the most recent information. Applications are allowed to cache past UUIDs of the ghost for quick matching, but should update the cache if the match fails. If the verification fails, the application should reject the registration of the ghost.  

**Important:** A ghost without a metainfo folder address should not be considered the same as a ghost with a metainfo folder address of the same name, unless it specifies a metainfo folder address via the home URL or metainfo field. For details on appending a UUID to an existing ghost, see [Directing to the metainfo folder via ghost](#directing-to-the-metainfo-folder-via-ghost).  

### Limitations

The UUID only protects ghosts that already have a home URL from being confused with or impersonated by others. It cannot protect ghosts that had no home URL in their history from being impersonated.  
