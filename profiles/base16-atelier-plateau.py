#!/usr/bin/python3
# Atelier Plateau for macOS Terminal
# License: MIT
# Scheme author: Bram de Haan (http://atelierbramdehaan.nl)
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
    "ANSIBlackColor": "0.16078431 0.14117647 0.14117647",
    "ANSIRedColor": "0.79215686 0.28627451 0.28627451",
    "ANSIGreenColor": "0.29411765 0.54509804 0.54509804",
    "ANSIYellowColor": "0.62745098 0.43137255 0.23137255",
    "ANSIBlueColor": "0.44705882 0.44705882 0.79215686",
    "ANSIMagentaColor": "0.51764706 0.39215686 0.76862745",
    "ANSICyanColor": "0.32941176 0.52156863 0.71372549",
    "ANSIWhiteColor": "0.90588235 0.87450980 0.87450980",
    "ANSIBrightBlackColor": "0.39607843 0.36470588 0.36470588",
    "ANSIBrightRedColor": "0.79215686 0.28627451 0.28627451",
    "ANSIBrightGreenColor": "0.29411765 0.54509804 0.54509804",
    "ANSIBrightYellowColor": "0.62745098 0.43137255 0.23137255",
    "ANSIBrightBlueColor": "0.44705882 0.44705882 0.79215686",
    "ANSIBrightMagentaColor": "0.51764706 0.39215686 0.76862745",
    "ANSIBrightCyanColor": "0.32941176 0.52156863 0.71372549",
    "ANSIBrightWhiteColor": "0.95686275 0.92549020 0.92549020",
    "BackgroundColor": "0.10588235 0.09411765 0.09411765",
    "TextColor": "0.54117647 0.52156863 0.52156863",
    "TextBoldColor": "0.54117647 0.52156863 0.52156863",
    "CursorColor": "0.54117647 0.52156863 0.52156863",
    "SelectionColor": "0.34509804 0.31372549 0.31372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Plateau"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Plateau.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
