#!/usr/bin/python3
# summercamp for macOS Terminal
# License: MIT
# Scheme author: zoe firi (zoefiri.github.io)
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
    "ANSIBlackColor": "0.16470588 0.14901961 0.10980392",
    "ANSIRedColor": "0.89019608 0.31764706 0.25882353",
    "ANSIGreenColor": "0.36078431 0.92156863 0.35294118",
    "ANSIYellowColor": "0.94901961 1.00000000 0.15294118",
    "ANSIBlueColor": "0.28235294 0.60784314 0.94117647",
    "ANSIMagentaColor": "1.00000000 0.50196078 0.50196078",
    "ANSICyanColor": "0.35294118 0.92156863 0.73725490",
    "ANSIWhiteColor": "0.72941176 0.71372549 0.58823529",
    "ANSIBrightBlackColor": "0.31372549 0.29411765 0.21960784",
    "ANSIBrightRedColor": "0.89019608 0.31764706 0.25882353",
    "ANSIBrightGreenColor": "0.36078431 0.92156863 0.35294118",
    "ANSIBrightYellowColor": "0.94901961 1.00000000 0.15294118",
    "ANSIBrightBlueColor": "0.28235294 0.60784314 0.94117647",
    "ANSIBrightMagentaColor": "1.00000000 0.50196078 0.50196078",
    "ANSIBrightCyanColor": "0.35294118 0.92156863 0.73725490",
    "ANSIBrightWhiteColor": "0.97254902 0.96078431 0.87058824",
    "BackgroundColor": "0.10980392 0.09411765 0.06274510",
    "TextColor": "0.45098039 0.43137255 0.33333333",
    "TextBoldColor": "0.45098039 0.43137255 0.33333333",
    "CursorColor": "0.45098039 0.43137255 0.33333333",
    "SelectionColor": "0.22745098 0.20784314 0.15294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "summercamp"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "summercamp.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
