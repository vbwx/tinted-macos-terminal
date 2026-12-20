#!/usr/bin/python3
# emil for macOS Terminal
# License: MIT
# Scheme author: limelier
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
    "ANSIBlackColor": "0.74509804 0.74509804 0.82352941",
    "ANSIRedColor": "0.95686275 0.22352941 0.47450980",
    "ANSIGreenColor": "0.00000000 0.45098039 0.65882353",
    "ANSIYellowColor": "1.00000000 0.40000000 0.60784314",
    "ANSIBlueColor": "0.27843137 0.07450980 0.59215686",
    "ANSIMagentaColor": "0.41176471 0.08627451 0.71372549",
    "ANSICyanColor": "0.12941176 0.33333333 0.83921569",
    "ANSIWhiteColor": "0.13333333 0.13333333 0.22745098",
    "ANSIBrightBlackColor": "0.48627451 0.48627451 0.59607843",
    "ANSIBrightRedColor": "0.95686275 0.22352941 0.47450980",
    "ANSIBrightGreenColor": "0.00000000 0.45098039 0.65882353",
    "ANSIBrightYellowColor": "1.00000000 0.40000000 0.60784314",
    "ANSIBrightBlueColor": "0.27843137 0.07450980 0.59215686",
    "ANSIBrightMagentaColor": "0.41176471 0.08627451 0.71372549",
    "ANSIBrightCyanColor": "0.12941176 0.33333333 0.83921569",
    "ANSIBrightWhiteColor": "0.10196078 0.10196078 0.18431373",
    "BackgroundColor": "0.93725490 0.93725490 0.93725490",
    "TextColor": "0.19215686 0.19215686 0.27058824",
    "TextBoldColor": "0.19215686 0.19215686 0.27058824",
    "CursorColor": "0.19215686 0.19215686 0.27058824",
    "SelectionColor": "0.61960784 0.61960784 0.68627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "emil"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "emil.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
