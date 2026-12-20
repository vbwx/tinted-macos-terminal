#!/usr/bin/python3
# Fruit Soda for macOS Terminal
# License: MIT
# Scheme author: jozip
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
    "ANSIBlackColor": "0.87843137 0.87058824 0.87843137",
    "ANSIRedColor": "0.99607843 0.24313725 0.19215686",
    "ANSIGreenColor": "0.27843137 0.96862745 0.29803922",
    "ANSIYellowColor": "0.96862745 0.88627451 0.01176471",
    "ANSIBlueColor": "0.16078431 0.19215686 0.87450980",
    "ANSIMagentaColor": "0.38039216 0.12156863 0.80784314",
    "ANSICyanColor": "0.05882353 0.61176471 0.99215686",
    "ANSIWhiteColor": "0.27843137 0.27058824 0.27058824",
    "ANSIBrightBlackColor": "0.70980392 0.70588235 0.71372549",
    "ANSIBrightRedColor": "0.99607843 0.24313725 0.19215686",
    "ANSIBrightGreenColor": "0.27843137 0.96862745 0.29803922",
    "ANSIBrightYellowColor": "0.96862745 0.88627451 0.01176471",
    "ANSIBrightBlueColor": "0.16078431 0.19215686 0.87450980",
    "ANSIBrightMagentaColor": "0.38039216 0.12156863 0.80784314",
    "ANSIBrightCyanColor": "0.05882353 0.61176471 0.99215686",
    "ANSIBrightWhiteColor": "0.17647059 0.17254902 0.17254902",
    "BackgroundColor": "0.94509804 0.92549020 0.94509804",
    "TextColor": "0.31764706 0.31764706 0.31764706",
    "TextBoldColor": "0.31764706 0.31764706 0.31764706",
    "CursorColor": "0.31764706 0.31764706 0.31764706",
    "SelectionColor": "0.84705882 0.83529412 0.83529412"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Fruit Soda"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Fruit Soda.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
