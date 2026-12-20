#!/usr/bin/python3
# Sundried for macOS Terminal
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
    "ANSIBlackColor": "0.18823529 0.16862745 0.16470588",
    "ANSIRedColor": "0.65098039 0.27450980 0.23921569",
    "ANSIGreenColor": "0.34117647 0.46274510 0.26666667",
    "ANSIYellowColor": "0.47058824 0.59607843 0.96862745",
    "ANSIBlueColor": "0.28235294 0.35294118 0.59607843",
    "ANSIMagentaColor": "0.52156863 0.27058824 0.31764706",
    "ANSICyanColor": "0.61176471 0.50588235 0.30588235",
    "ANSIWhiteColor": "0.78431373 0.78431373 0.78431373",
    "ANSIBrightBlackColor": "0.41960784 0.41960784 0.40392157",
    "ANSIBrightRedColor": "0.66666667 0.00000000 0.04705882",
    "ANSIBrightGreenColor": "0.07058824 0.54901961 0.12549020",
    "ANSIBrightYellowColor": "0.98823529 0.41568627 0.12549020",
    "ANSIBrightBlueColor": "0.47058824 0.59607843 0.96862745",
    "ANSIBrightMagentaColor": "0.98823529 0.53725490 0.62745098",
    "ANSIBrightCyanColor": "0.98039216 0.82745098 0.51764706",
    "ANSIBrightWhiteColor": "1.00000000 0.99607843 0.99607843",
    "BackgroundColor": "0.10196078 0.09411765 0.09411765",
    "TextColor": "0.66274510 0.66274510 0.65490196",
    "TextBoldColor": "0.66274510 0.66274510 0.65490196",
    "CursorColor": "0.66274510 0.66274510 0.65490196",
    "SelectionColor": "0.30196078 0.30196078 0.27843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sundried"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sundried.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
