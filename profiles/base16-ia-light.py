#!/usr/bin/python3
# iA Light for macOS Terminal
# License: MIT
# Scheme author: iA Inc. (modified by aramisgithub)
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
    "ANSIBlackColor": "0.87058824 0.87058824 0.87058824",
    "ANSIRedColor": "0.61176471 0.35294118 0.00784314",
    "ANSIGreenColor": "0.21960784 0.47058824 0.10980392",
    "ANSIYellowColor": "0.76862745 0.50980392 0.09411765",
    "ANSIBlueColor": "0.28235294 0.72941176 0.76078431",
    "ANSIMagentaColor": "0.66274510 0.27058824 0.59607843",
    "ANSICyanColor": "0.17647059 0.41960784 0.69411765",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.53725490 0.53725490 0.53725490",
    "ANSIBrightRedColor": "0.61176471 0.35294118 0.00784314",
    "ANSIBrightGreenColor": "0.21960784 0.47058824 0.10980392",
    "ANSIBrightYellowColor": "0.76862745 0.50980392 0.09411765",
    "ANSIBrightBlueColor": "0.28235294 0.72941176 0.76078431",
    "ANSIBrightMagentaColor": "0.66274510 0.27058824 0.59607843",
    "ANSIBrightCyanColor": "0.17647059 0.41960784 0.69411765",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.96470588 0.96470588 0.96470588",
    "TextColor": "0.09411765 0.09411765 0.09411765",
    "TextBoldColor": "0.09411765 0.09411765 0.09411765",
    "CursorColor": "0.09411765 0.09411765 0.09411765",
    "SelectionColor": "0.74117647 0.89803922 0.94901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "iA Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "iA Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
