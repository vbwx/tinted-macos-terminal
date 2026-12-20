#!/usr/bin/python3
# Windows High Contrast for macOS Terminal
# License: MIT
# Scheme author: Fergus Collins (https://github.com/ferguscollins)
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
    "ANSIBlackColor": "0.10980392 0.10980392 0.10980392",
    "ANSIRedColor": "0.98823529 0.32941176 0.32941176",
    "ANSIGreenColor": "0.32941176 0.98823529 0.32941176",
    "ANSIYellowColor": "0.98823529 0.98823529 0.32941176",
    "ANSIBlueColor": "0.32941176 0.32941176 0.98823529",
    "ANSIMagentaColor": "0.98823529 0.32941176 0.98823529",
    "ANSICyanColor": "0.32941176 0.98823529 0.98823529",
    "ANSIWhiteColor": "0.87058824 0.87058824 0.87058824",
    "ANSIBrightBlackColor": "0.32941176 0.32941176 0.32941176",
    "ANSIBrightRedColor": "0.98823529 0.32941176 0.32941176",
    "ANSIBrightGreenColor": "0.32941176 0.98823529 0.32941176",
    "ANSIBrightYellowColor": "0.98823529 0.98823529 0.32941176",
    "ANSIBrightBlueColor": "0.32941176 0.32941176 0.98823529",
    "ANSIBrightMagentaColor": "0.98823529 0.32941176 0.98823529",
    "ANSIBrightCyanColor": "0.32941176 0.98823529 0.98823529",
    "ANSIBrightWhiteColor": "0.98823529 0.98823529 0.98823529",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.75294118 0.75294118 0.75294118",
    "TextBoldColor": "0.75294118 0.75294118 0.75294118",
    "CursorColor": "0.75294118 0.75294118 0.75294118",
    "SelectionColor": "0.21960784 0.21960784 0.21960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Windows High Contrast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Windows High Contrast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
