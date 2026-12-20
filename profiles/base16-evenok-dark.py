#!/usr/bin/python3
# Evenok Dark for macOS Terminal
# License: MIT
# Scheme author: Mekeor Melire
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.12549020",
    "ANSIRedColor": "0.96078431 0.43921569 0.54117647",
    "ANSIGreenColor": "0.32941176 0.73725490 0.36078431",
    "ANSIYellowColor": "0.72156863 0.63921569 0.00000000",
    "ANSIBlueColor": "0.00000000 0.68627451 0.94901961",
    "ANSIMagentaColor": "0.56470588 0.58431373 1.00000000",
    "ANSICyanColor": "0.00000000 0.72941176 0.70196078",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.31372549 0.31372549 0.31372549",
    "ANSIBrightRedColor": "0.96078431 0.43921569 0.54117647",
    "ANSIBrightGreenColor": "0.32941176 0.73725490 0.36078431",
    "ANSIBrightYellowColor": "0.72156863 0.63921569 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.68627451 0.94901961",
    "ANSIBrightMagentaColor": "0.56470588 0.58431373 1.00000000",
    "ANSIBrightCyanColor": "0.00000000 0.72941176 0.70196078",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.18823529 0.18823529 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Evenok Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Evenok Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
