#!/usr/bin/python3
# Gruvbox dark for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming), morhetz (https://github.com/morhetz/gruvbox)
# Scheme system: base16
# Template author: vbwx (https://github.com/vbwx)

import plistlib, sys, os

def color_plist(color):
    plist = {
        "$archiver": "NSKeyedArchiver",
        "$objects": [
            "$null",
            {
                "$class": plistlib.UID(2),
                "NSColorSpace": 2,
                "NSRGB": color.encode("ascii") + b"\0"
            },
            {
                "$classes": ["NSColor", "NSObject"],
                "$classname": "NSColor"
            }
        ],
        "$top": {
            "root": plistlib.UID(1),
        },
        "$version": 100000
    }
    return plistlib.dumps(plist, fmt=plistlib.FMT_BINARY)

path = os.path.dirname(os.path.abspath(__file__))
template_path = os.path.normpath(path + "/../templates")
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base16")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.23529412 0.21960784 0.21176471",
    "ANSIRedColor": "0.80000000 0.14117647 0.11372549",
    "ANSIGreenColor": "0.59607843 0.59215686 0.10196078",
    "ANSIYellowColor": "0.84313725 0.60000000 0.12941176",
    "ANSIBlueColor": "0.27058824 0.52156863 0.53333333",
    "ANSIMagentaColor": "0.69411765 0.38431373 0.52549020",
    "ANSICyanColor": "0.40784314 0.61568627 0.41568627",
    "ANSIWhiteColor": "0.98431373 0.94509804 0.78039216",
    "ANSIBrightBlackColor": "0.40000000 0.36078431 0.32941176",
    "ANSIBrightRedColor": "0.80000000 0.14117647 0.11372549",
    "ANSIBrightGreenColor": "0.59607843 0.59215686 0.10196078",
    "ANSIBrightYellowColor": "0.84313725 0.60000000 0.12941176",
    "ANSIBrightBlueColor": "0.27058824 0.52156863 0.53333333",
    "ANSIBrightMagentaColor": "0.69411765 0.38431373 0.52549020",
    "ANSIBrightCyanColor": "0.40784314 0.61568627 0.41568627",
    "ANSIBrightWhiteColor": "0.97647059 0.96078431 0.84313725",
    "BackgroundColor": "0.15686275 0.15686275 0.15686275",
    "TextColor": "0.92156863 0.85882353 0.69803922",
    "TextBoldColor": "0.92156863 0.85882353 0.69803922",
    "CursorColor": "0.92156863 0.85882353 0.69803922",
    "SelectionColor": "0.31372549 0.28627451 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
