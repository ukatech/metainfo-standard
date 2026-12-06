#!/usr/bin/env python
"""Generate the diagrams of the README (SVG) in four languages.

Run:  python -I images/make-diagrams.py
Output: images/placement-<lang>.svg and images/uuid-<lang>.svg
"""
import os
from xml.sax.saxutils import escape

HERE = os.path.dirname(os.path.abspath(__file__))

FS = 14          # font size
LH = 21          # line height
PADX = 16
PADY = 10
MARGIN = 24
FONT = ("'Segoe UI','Hiragino Sans','Yu Gothic UI','Meiryo','Noto Sans CJK JP',"
        "'Microsoft YaHei','PingFang SC','Microsoft JhengHei','PingFang TC',sans-serif")

INK = "#24292f"
LINE = "#57606a"
BOX_FILL = "#f6f8fa"
BOX_STROKE = "#8c959f"
FRAME = "#d0d7de"


def text_width(s):
    w = 0.0
    for c in s:
        w += FS if ord(c) >= 0x2E80 else FS * 0.55
    return w


class Box:
    def __init__(self, lines):
        self.lines = lines if isinstance(lines, list) else [lines]
        self.w = max(text_width(l) for l in self.lines) + PADX * 2
        self.h = len(self.lines) * LH + PADY * 2
        self.x = 0.0
        self.cy = 0.0

    @property
    def right(self):
        return self.x + self.w

    def svg(self):
        top = self.cy - self.h / 2
        out = [f'<rect x="{self.x:.1f}" y="{top:.1f}" width="{self.w:.1f}" height="{self.h:.1f}" '
               f'rx="8" fill="{BOX_FILL}" stroke="{BOX_STROKE}" stroke-width="1.2"/>']
        n = len(self.lines)
        for i, l in enumerate(self.lines):
            ty = self.cy + (i - (n - 1) / 2) * LH + FS * 0.35
            out.append(f'<text x="{self.x + self.w / 2:.1f}" y="{ty:.1f}" text-anchor="middle">{escape(l)}</text>')
        return "\n".join(out)


def arrow_path(points):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="1.5" marker-end="url(#ah)"/>'


LABEL_FS = 12
LABEL_LH = 15
LABEL_MAXW = 150


def label_width(s):
    return sum(LABEL_FS if ord(c) >= 0x2E80 else LABEL_FS * 0.6 for c in s)


def wrap_label(label):
    """Greedy wrap: a CJK character is a token, a run of other characters is one token."""
    tokens, cur = [], ""
    for c in label:
        if ord(c) >= 0x2E80:
            if cur:
                tokens.append(cur)
                cur = ""
            tokens.append(c)
        elif c == " ":
            cur += c
            tokens.append(cur)
            cur = ""
        else:
            cur += c
    if cur:
        tokens.append(cur)
    lines, line = [], ""
    for tk in tokens:
        if line and label_width((line + tk).rstrip()) > LABEL_MAXW:
            lines.append(line.rstrip())
            line = tk
        else:
            line += tk
    if line:
        lines.append(line.rstrip())
    return lines


def edge_label(x1, x2, y, label):
    if not label:
        return ""
    lines = wrap_label(label)
    out = []
    for i, l in enumerate(lines):
        ly = y - 7 - (len(lines) - 1 - i) * LABEL_LH
        out.append(f'<text x="{(x1 + x2) / 2:.1f}" y="{ly:.1f}" text-anchor="middle" '
                   f'font-size="{LABEL_FS}" fill="{LINE}">{escape(l)}</text>')
    return "\n".join(out)


def wrap(width, height, title, body, lang):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" height="{height:.0f}" role="img" aria-label="{escape(title)}" xml:lang="{lang}">
<title>{escape(title)}</title>
<defs>
<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/>
</marker>
</defs>
<rect x="0.5" y="0.5" width="{width - 1:.0f}" height="{height - 1:.0f}" rx="10" fill="#ffffff" stroke="{FRAME}"/>
<g font-family="{FONT}" font-size="{FS}" fill="{INK}">
{body}
</g>
</svg>
'''


def placement(t, lang):
    A, B, C, D, E, F = (Box(t[k]) for k in "ABCDEF")
    lab_ab, lab_c, lab_d, lab_read = t["ab"], t["c"], t["d"], t["read"]

    def lw(label):
        return max(label_width(l) for l in wrap_label(label))

    gap1 = max(56, lw(lab_ab) + 32)
    gap2 = 20 + max(lw(lab_c), lw(lab_d)) + 32
    gap3 = max(60, lw(lab_read) + 32)

    A.x = MARGIN
    B.x = A.right + gap1
    C.x = D.x = B.right + gap2
    E.x = F.x = C.x + max(C.w, D.w) + gap3

    row1 = max(C.h, E.h)
    row2 = max(D.h, F.h)
    top = MARGIN + 16
    C.cy = E.cy = top + row1 / 2
    D.cy = F.cy = C.cy + row1 / 2 + 44 + row2 / 2
    A.cy = B.cy = (C.cy + D.cy) / 2

    width = E.x + max(E.w, F.w) + MARGIN
    height = D.cy + row2 / 2 + MARGIN

    xm = B.right + 20
    parts = [
        arrow_path([(A.right, A.cy), (B.x, B.cy)]),
        edge_label(A.right, B.x, A.cy, lab_ab),
        arrow_path([(B.right, B.cy), (xm, B.cy), (xm, C.cy), (C.x, C.cy)]),
        edge_label(xm, C.x, C.cy, lab_c),
        arrow_path([(B.right, B.cy), (xm, B.cy), (xm, D.cy), (D.x, D.cy)]),
        edge_label(xm, D.x, D.cy, lab_d),
        arrow_path([(C.right, C.cy), (E.x, E.cy)]),
        edge_label(C.right, E.x, C.cy, lab_read),
        arrow_path([(D.right, D.cy), (F.x, F.cy)]),
        edge_label(D.right, F.x, D.cy, lab_read),
    ] + [b.svg() for b in (A, B, C, D, E, F)]
    return wrap(width, height, t["title"], "\n".join(parts), lang)


def uuid(t, lang):
    boxes = [Box(x) for x in t["steps"]]
    gap = 40
    x = MARGIN
    for b in boxes:
        b.x = x
        x = b.right + gap
    width = x - gap + MARGIN
    rowh = max(b.h for b in boxes)
    cy = MARGIN + rowh / 2
    for b in boxes:
        b.cy = cy
    height = cy + rowh / 2 + MARGIN
    parts = [arrow_path([(a.right, cy), (b.x, cy)]) for a, b in zip(boxes, boxes[1:])]
    parts += [b.svg() for b in boxes]
    return wrap(width, height, t["title"], "\n".join(parts), lang)


PLACEMENT = {
    "ja": dict(
        title="metainfoフォルダの置き場所と、読むアプリ",
        A="ゴーストの作者", ab="作る", B=".ukagaka フォルダ",
        c="NARとネットワーク更新に含める", C="ゴーストの中の .ukagaka",
        d="GitHubなどに置く", D="ネット上の .ukagaka",
        read="読む",
        E=["手元で動くアプリ", "（ゴースト管理ツールなど）"],
        F=["Webサービス", "（ゴースト紹介サイトなど）"],
    ),
    "en": dict(
        title="Where the metainfo folder is placed, and which apps read it",
        A="Ghost author", ab="creates", B=".ukagaka folder",
        c="include in NAR and network update", C=".ukagaka inside the ghost",
        d="publish on GitHub etc.", D=".ukagaka online",
        read="read by",
        E=["Apps on the user's PC", "(ghost managers, etc.)"],
        F=["Web services", "(ghost introduction sites, etc.)"],
    ),
    "cn": dict(
        title="metainfo文件夹的存放位置，以及读取它的应用",
        A="ghost作者", ab="创建", B=".ukagaka文件夹",
        c="包含在nar和网络更新中", C="ghost内的.ukagaka",
        d="放到GitHub等处", D="网络上的.ukagaka",
        read="读取",
        E=["本地运行的应用", "（ghost管理工具等）"],
        F=["web服务", "（ghost介绍网站等）"],
    ),
    "tw": dict(
        title="metainfo 資料夾的存放位置，以及讀取它的應用程式",
        A="ghost 作者", ab="建立", B=".ukagaka 資料夾",
        c="包含在 nar 和網路更新中", C="ghost 內的 .ukagaka",
        d="放到 GitHub 等處", D="網路上的 .ukagaka",
        read="讀取",
        E=["在本機執行的應用程式", "（ghost 管理工具等）"],
        F=["web 服務", "（ghost 介紹網站等）"],
    ),
}

UUID = {
    "ja": dict(
        title="UUIDの作り方",
        steps=["uuidvalue を決める", ["uuid_base があれば", "後ろに足す"],
               ["UTF8 にして", "MD5 を求める"], "base64 にする", "UUID"],
    ),
    "en": dict(
        title="How to make a UUID",
        steps=["Decide uuidvalue", ["Append uuid_base", "if there is one"],
               ["Encode as UTF8", "and take the MD5"], "base64", "UUID"],
    ),
    "cn": dict(
        title="uuid的生成方法",
        steps=["确定uuidvalue", ["若有uuid_base", "则附加在后面"],
               ["以UTF8编码", "并计算MD5"], "base64编码", "uuid"],
    ),
    "tw": dict(
        title="uuid 的產生方法",
        steps=["決定 uuidvalue", ["若有 uuid_base", "則附加在後面"],
               ["以 UTF8 編碼", "並計算 MD5"], "base64 編碼", "uuid"],
    ),
}

XML_LANG = {"ja": "ja", "en": "en", "cn": "zh-Hans", "tw": "zh-Hant"}

if __name__ == "__main__":
    for lang in ("ja", "en", "cn", "tw"):
        for name, make, data in (("placement", placement, PLACEMENT), ("uuid", uuid, UUID)):
            path = os.path.join(HERE, f"{name}-{lang}.svg")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(make(data[lang], XML_LANG[lang]))
            print("wrote", path)
