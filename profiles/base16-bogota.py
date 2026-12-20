#!/usr/bin/python3
# Bogota for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.18431373 0.10588235 0.10588235",
    "ANSIRedColor": "0.98823529 0.38039216 0.55294118",
    "ANSIGreenColor": "0.48235294 0.84705882 0.56078431",
    "ANSIYellowColor": "1.00000000 0.92941176 0.53725490",
    "ANSIBlueColor": "0.27843137 0.90196078 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.60000000 0.60000000",
    "ANSICyanColor": "0.27843137 0.90196078 1.00000000",
    "ANSIWhiteColor": "0.97647059 0.95686275 1.00000000",
    "ANSIBrightBlackColor": "0.32156863 0.31372549 0.32549020",
    "ANSIBrightRedColor": "0.98823529 0.38039216 0.55294118",
    "ANSIBrightGreenColor": "0.48235294 0.84705882 0.56078431",
    "ANSIBrightYellowColor": "1.00000000 0.92941176 0.53725490",
    "ANSIBrightBlueColor": "0.27843137 0.90196078 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.60000000 0.60000000",
    "ANSIBrightCyanColor": "0.27843137 0.90196078 1.00000000",
    "ANSIBrightWhiteColor": "0.96862745 0.94509804 1.00000000",
    "BackgroundColor": "0.12549020 0.04313725 0.03921569",
    "TextColor": "0.96862745 0.94509804 1.00000000",
    "TextBoldColor": "0.96862745 0.94509804 1.00000000",
    "CursorColor": "0.96862745 0.94509804 1.00000000",
    "SelectionColor": "0.22745098 0.15294118 0.15294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Bogota"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Bogota.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
