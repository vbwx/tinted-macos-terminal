#!/usr/bin/python3
# Primer Light for macOS Terminal
# License: MIT
# Scheme author: Jimmy Lin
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
    "ANSIBlackColor": "0.88235294 0.89411765 0.90980392",
    "ANSIRedColor": "0.84313725 0.22745098 0.28627451",
    "ANSIGreenColor": "0.15686275 0.65490196 0.27058824",
    "ANSIYellowColor": "1.00000000 0.82745098 0.23921569",
    "ANSIBlueColor": "0.01176471 0.40000000 0.83921569",
    "ANSIMagentaColor": "0.91764706 0.29019608 0.66666667",
    "ANSICyanColor": "0.47450980 0.72156863 1.00000000",
    "ANSIWhiteColor": "0.14117647 0.16078431 0.18039216",
    "ANSIBrightBlackColor": "0.58431373 0.61568627 0.64705882",
    "ANSIBrightRedColor": "0.84313725 0.22745098 0.28627451",
    "ANSIBrightGreenColor": "0.15686275 0.65490196 0.27058824",
    "ANSIBrightYellowColor": "1.00000000 0.82745098 0.23921569",
    "ANSIBrightBlueColor": "0.01176471 0.40000000 0.83921569",
    "ANSIBrightMagentaColor": "0.91764706 0.29019608 0.66666667",
    "ANSIBrightCyanColor": "0.47450980 0.72156863 1.00000000",
    "ANSIBrightWhiteColor": "0.10588235 0.12156863 0.13725490",
    "BackgroundColor": "0.98039216 0.98431373 0.98823529",
    "TextColor": "0.18431373 0.21176471 0.23921569",
    "TextBoldColor": "0.18431373 0.21176471 0.23921569",
    "CursorColor": "0.18431373 0.21176471 0.23921569",
    "SelectionColor": "0.81960784 0.83529412 0.85490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Primer Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Primer Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
