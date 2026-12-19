import os
import re
import shutil

src_root = r"C:\OpenCode\IMDbPlus\IMDb+\Skin"
dst_root = os.path.join(src_root, "Titan")
os.makedirs(os.path.join(dst_root, "Media", "Logos"), exist_ok=True)
layout_tags = ["posX", "posY", "width", "height", "spinPosX", "spinPosY",
               "IconXOff", "IconYOff", "textXOff", "textYOff", "textXOff2",
               "textYOff2", "textXOff3", "textYOff3"]

def scale_xml(text):
    def repl(m):
        tag = m.group(1)
        val = m.group(2)
        if tag in layout_tags and val.strip().isdigit():
            val = str(int(round(int(val) * 1.5)))
        return "<%s>%s</%s>" % (tag, val, tag)
    return re.sub(r"<(%s)>([^<]*)</\1>" % "|".join(layout_tags), repl, text)

for name in ("IMDb+.xml", "DialogMultiSelect.xml"):
    src = os.path.join(src_root, "DefaultWide", name)
    dst = os.path.join(dst_root, name)
    txt = open(src, encoding="utf-8-sig").read()
    if name == "IMDb+.xml":
        txt = txt.replace("<allowoverlay>yes</allowoverlay>",
                          "<allowoverlay>yes</allowoverlay>\n\t<define>#header.label:</define>")
        txt = txt.replace("<texture>Background_moving.png</texture>",
                          "<texture>background.png</texture>")
    txt = scale_xml(txt)
    if name == "IMDb+.xml":
        txt = txt.replace("<posY>60</posY>", "<posY>130</posY>", 1)  # header below top bar
        txt = txt.replace("<posY>192</posY>", "<posY>230</posY>", 1)
        txt = txt.replace("<height>630</height>", "<height>600</height>", 1)
        txt = txt.replace("<posY>732</posY>", "<posY>850</posY>", 1)  # counter
        txt = txt.replace("<posY>822</posY>", "<posY>880</posY>", 1)  # description
        txt = txt.replace("<height>720</height>", "<height>190</height>", 1)
        txt = txt.replace("<posY>1125</posY>", "<posY>760</posY>", 1)  # logo
        txt = txt.replace("<height>618</height>", "<height>310</height>", 1)
    open(dst, "w", encoding="utf-8").write(txt)
    print("wrote", dst)

for rel in ("Media/hover_imdb+.png", "Media/Logos/imdb+.png"):
    src = os.path.join(src_root, "DefaultWide", rel)
    dst = os.path.join(dst_root, rel)
    shutil.copyfile(src, dst)
    print("copied", dst)
