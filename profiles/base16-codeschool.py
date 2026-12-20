#!/usr/bin/python3
# Codeschool for macOS Terminal
# License: MIT
# Scheme author: blockloop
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
    "ANSIBlackColor": "0.10980392 0.21176471 0.34117647",
    "ANSIRedColor": "0.16470588 0.32941176 0.56862745",
    "ANSIGreenColor": "0.13725490 0.47450980 0.52549020",
    "ANSIYellowColor": "0.62745098 0.23137255 0.11764706",
    "ANSIBlueColor": "0.28235294 0.30196078 0.47450980",
    "ANSIMagentaColor": "0.77254902 0.59607843 0.12549020",
    "ANSICyanColor": "0.69019608 0.18431373 0.18823529",
    "ANSIWhiteColor": "0.65490196 0.81176471 0.63921569",
    "ANSIBrightBlackColor": "0.24705882 0.28627451 0.26666667",
    "ANSIBrightRedColor": "0.16470588 0.32941176 0.56862745",
    "ANSIBrightGreenColor": "0.13725490 0.47450980 0.52549020",
    "ANSIBrightYellowColor": "0.62745098 0.23137255 0.11764706",
    "ANSIBrightBlueColor": "0.28235294 0.30196078 0.47450980",
    "ANSIBrightMagentaColor": "0.77254902 0.59607843 0.12549020",
    "ANSIBrightCyanColor": "0.69019608 0.18431373 0.18823529",
    "ANSIBrightWhiteColor": "0.70980392 0.84705882 0.96470588",
    "BackgroundColor": "0.13725490 0.17254902 0.19215686",
    "TextColor": "0.61960784 0.65490196 0.65098039",
    "TextBoldColor": "0.61960784 0.65490196 0.65098039",
    "CursorColor": "0.61960784 0.65490196 0.65098039",
    "SelectionColor": "0.16470588 0.20392157 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Codeschool"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Codeschool.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
