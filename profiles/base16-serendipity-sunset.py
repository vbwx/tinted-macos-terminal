#!/usr/bin/python3
# Serendipity Sunset for macOS Terminal
# License: MIT
# Scheme author: Micheal Andreuzza (https://michaelandreuzza.com/)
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
    "ANSIBlackColor": "0.15294118 0.16078431 0.21960784",
    "ANSIRedColor": "0.81960784 0.56862745 0.56078431",
    "ANSIGreenColor": "0.43921569 0.60784314 0.74117647",
    "ANSIYellowColor": "0.63921569 0.57254902 0.86274510",
    "ANSIBlueColor": "0.62745098 0.71372549 0.90980392",
    "ANSIMagentaColor": "0.63921569 0.57254902 0.86274510",
    "ANSICyanColor": "0.83921569 0.70588235 0.70588235",
    "ANSIWhiteColor": "0.87058824 0.87843137 0.93725490",
    "ANSIBrightBlackColor": "0.55294118 0.56078431 0.61960784",
    "ANSIBrightRedColor": "0.81960784 0.56862745 0.56078431",
    "ANSIBrightGreenColor": "0.43921569 0.60784314 0.74117647",
    "ANSIBrightYellowColor": "0.63921569 0.57254902 0.86274510",
    "ANSIBrightBlueColor": "0.62745098 0.71372549 0.90980392",
    "ANSIBrightMagentaColor": "0.63921569 0.57254902 0.86274510",
    "ANSIBrightCyanColor": "0.83921569 0.70588235 0.70588235",
    "ANSIBrightWhiteColor": "0.12549020 0.13333333 0.19215686",
    "BackgroundColor": "0.12549020 0.13333333 0.19215686",
    "TextColor": "0.87058824 0.87843137 0.93725490",
    "TextBoldColor": "0.87058824 0.87843137 0.93725490",
    "CursorColor": "0.87058824 0.87843137 0.93725490",
    "SelectionColor": "0.15294118 0.16078431 0.21960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Serendipity Sunset"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Serendipity Sunset.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
