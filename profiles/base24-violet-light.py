#!/usr/bin/python3
# Violet Light for macOS Terminal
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
    "ANSIBlackColor": "0.33725490 0.34901961 0.36078431",
    "ANSIRedColor": "0.78823529 0.29803922 0.13333333",
    "ANSIGreenColor": "0.52156863 0.59607843 0.10980392",
    "ANSIYellowColor": "0.12549020 0.45882353 0.78039216",
    "ANSIBlueColor": "0.18039216 0.54509804 0.80784314",
    "ANSIMagentaColor": "0.81960784 0.22745098 0.50980392",
    "ANSICyanColor": "0.19607843 0.63137255 0.59607843",
    "ANSIWhiteColor": "0.82745098 0.81568627 0.78823529",
    "ANSIBrightBlackColor": "0.40784314 0.41568627 0.41568627",
    "ANSIBrightRedColor": "0.74117647 0.21176471 0.07058824",
    "ANSIBrightGreenColor": "0.44705882 0.53725490 0.01176471",
    "ANSIBrightYellowColor": "0.64705882 0.46666667 0.01568627",
    "ANSIBrightBlueColor": "0.12549020 0.45882353 0.78039216",
    "ANSIBrightMagentaColor": "0.77647059 0.10588235 0.43137255",
    "ANSIBrightCyanColor": "0.14509804 0.56862745 0.52156863",
    "ANSIBrightWhiteColor": "0.78431373 0.77254902 0.74117647",
    "BackgroundColor": "0.98823529 0.95686275 0.86274510",
    "TextColor": "0.68627451 0.68235294 0.66274510",
    "TextBoldColor": "0.68627451 0.68235294 0.66274510",
    "CursorColor": "0.68627451 0.68235294 0.66274510",
    "SelectionColor": "0.27058824 0.28235294 0.29411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Violet Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Violet Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
