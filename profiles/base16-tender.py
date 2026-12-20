#!/usr/bin/python3
# tender for macOS Terminal
# License: MIT
# Scheme author: Jacobo Tabernero (https://github/com/jacoborus/tender.vim)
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
    "ANSIBlackColor": "0.21960784 0.21960784 0.21960784",
    "ANSIRedColor": "0.95686275 0.21568627 0.32549020",
    "ANSIGreenColor": "0.78823529 0.81568627 0.36078431",
    "ANSIYellowColor": "1.00000000 0.76078431 0.29411765",
    "ANSIBlueColor": "0.70196078 0.87058824 0.93725490",
    "ANSIMagentaColor": "0.82745098 0.72549020 0.52941176",
    "ANSICyanColor": "0.45098039 0.80784314 0.95686275",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.29803922 0.29803922 0.29803922",
    "ANSIBrightRedColor": "0.95686275 0.21568627 0.32549020",
    "ANSIBrightGreenColor": "0.78823529 0.81568627 0.36078431",
    "ANSIBrightYellowColor": "1.00000000 0.76078431 0.29411765",
    "ANSIBrightBlueColor": "0.70196078 0.87058824 0.93725490",
    "ANSIBrightMagentaColor": "0.82745098 0.72549020 0.52941176",
    "ANSIBrightCyanColor": "0.45098039 0.80784314 0.95686275",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.15686275 0.15686275 0.15686275",
    "TextColor": "0.93333333 0.93333333 0.93333333",
    "TextBoldColor": "0.93333333 0.93333333 0.93333333",
    "CursorColor": "0.93333333 0.93333333 0.93333333",
    "SelectionColor": "0.28235294 0.28235294 0.28235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "tender"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "tender.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
