#!/usr/bin/python3
# Ashes for macOS Terminal
# License: MIT
# Scheme author: Jannik Siebert (https://github.com/janniks)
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
    "ANSIBlackColor": "0.22352941 0.24705882 0.27058824",
    "ANSIRedColor": "0.78039216 0.68235294 0.58431373",
    "ANSIGreenColor": "0.58431373 0.78039216 0.68235294",
    "ANSIYellowColor": "0.68235294 0.78039216 0.58431373",
    "ANSIBlueColor": "0.68235294 0.58431373 0.78039216",
    "ANSIMagentaColor": "0.78039216 0.58431373 0.68235294",
    "ANSICyanColor": "0.58431373 0.68235294 0.78039216",
    "ANSIWhiteColor": "0.87450980 0.88627451 0.89803922",
    "ANSIBrightBlackColor": "0.45490196 0.48627451 0.51764706",
    "ANSIBrightRedColor": "0.78039216 0.68235294 0.58431373",
    "ANSIBrightGreenColor": "0.58431373 0.78039216 0.68235294",
    "ANSIBrightYellowColor": "0.68235294 0.78039216 0.58431373",
    "ANSIBrightBlueColor": "0.68235294 0.58431373 0.78039216",
    "ANSIBrightMagentaColor": "0.78039216 0.58431373 0.68235294",
    "ANSIBrightCyanColor": "0.58431373 0.68235294 0.78039216",
    "ANSIBrightWhiteColor": "0.95294118 0.95686275 0.96078431",
    "BackgroundColor": "0.10980392 0.12549020 0.13725490",
    "TextColor": "0.78039216 0.80000000 0.81960784",
    "TextBoldColor": "0.78039216 0.80000000 0.81960784",
    "CursorColor": "0.78039216 0.80000000 0.81960784",
    "SelectionColor": "0.33725490 0.36862745 0.39607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ashes"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ashes.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
