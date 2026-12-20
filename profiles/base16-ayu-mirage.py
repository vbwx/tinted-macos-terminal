#!/usr/bin/python3
# Ayu Mirage for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming), Ayu Theme (https://github.com/ayu-theme)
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
    "ANSIBlackColor": "0.14117647 0.16078431 0.21176471",
    "ANSIRedColor": "0.94901961 0.52941176 0.47450980",
    "ANSIGreenColor": "0.83529412 1.00000000 0.50196078",
    "ANSIYellowColor": "1.00000000 0.81960784 0.45098039",
    "ANSIBlueColor": "0.45098039 0.81568627 1.00000000",
    "ANSIMagentaColor": "0.83137255 0.74901961 1.00000000",
    "ANSICyanColor": "0.58431373 0.90196078 0.79607843",
    "ANSIWhiteColor": "0.85098039 0.84313725 0.80784314",
    "ANSIBrightBlackColor": "0.29019608 0.31372549 0.34901961",
    "ANSIBrightRedColor": "0.94901961 0.52941176 0.47450980",
    "ANSIBrightGreenColor": "0.83529412 1.00000000 0.50196078",
    "ANSIBrightYellowColor": "1.00000000 0.81960784 0.45098039",
    "ANSIBrightBlueColor": "0.45098039 0.81568627 1.00000000",
    "ANSIBrightMagentaColor": "0.83137255 0.74901961 1.00000000",
    "ANSIBrightCyanColor": "0.58431373 0.90196078 0.79607843",
    "ANSIBrightWhiteColor": "0.95294118 0.95686275 0.96078431",
    "BackgroundColor": "0.12156863 0.14117647 0.18823529",
    "TextColor": "0.80000000 0.79215686 0.76078431",
    "TextBoldColor": "0.80000000 0.79215686 0.76078431",
    "CursorColor": "0.80000000 0.79215686 0.76078431",
    "SelectionColor": "0.19607843 0.21960784 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ayu Mirage"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ayu Mirage.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
