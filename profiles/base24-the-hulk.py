#!/usr/bin/python3
# The Hulk for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.10588235 0.11372549 0.11764706",
    "ANSIRedColor": "0.14509804 0.61568627 0.10196078",
    "ANSIGreenColor": "0.07450980 0.80784314 0.18431373",
    "ANSIYellowColor": "0.30980392 0.41568627 0.58431373",
    "ANSIBlueColor": "0.14117647 0.14117647 0.95686275",
    "ANSIMagentaColor": "0.39215686 0.11764706 0.45098039",
    "ANSICyanColor": "0.21568627 0.54901961 0.66274510",
    "ANSIWhiteColor": "0.84705882 0.84705882 0.81568627",
    "ANSIBrightBlackColor": "0.44705882 0.45490196 0.45098039",
    "ANSIBrightRedColor": "0.55294118 1.00000000 0.16470588",
    "ANSIBrightGreenColor": "0.28235294 1.00000000 0.46274510",
    "ANSIBrightYellowColor": "0.22745098 0.99607843 0.08235294",
    "ANSIBrightBlueColor": "0.30980392 0.41568627 0.58431373",
    "ANSIBrightMagentaColor": "0.44705882 0.34117647 0.61568627",
    "ANSIBrightCyanColor": "0.24705882 0.52156863 0.64705882",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.87843137",
    "BackgroundColor": "0.10588235 0.11372549 0.11764706",
    "TextColor": "0.71372549 0.71372549 0.69411765",
    "TextBoldColor": "0.71372549 0.71372549 0.69411765",
    "CursorColor": "0.71372549 0.71372549 0.69411765",
    "SelectionColor": "0.31372549 0.32549020 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "The Hulk"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "The Hulk.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
