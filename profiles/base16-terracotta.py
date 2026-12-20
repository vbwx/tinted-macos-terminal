#!/usr/bin/python3
# Terracotta for macOS Terminal
# License: MIT
# Scheme author: Alexander Rossell Hayes (https://github.com/rossellhayes)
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
    "ANSIBlackColor": "0.87450980 0.83921569 0.81960784",
    "ANSIRedColor": "0.65490196 0.31372549 0.27058824",
    "ANSIGreenColor": "0.47843137 0.53725490 0.29019608",
    "ANSIYellowColor": "0.80784314 0.58039216 0.24313725",
    "ANSIBlueColor": "0.38431373 0.33333333 0.45490196",
    "ANSIMagentaColor": "0.55294118 0.34901961 0.40784314",
    "ANSICyanColor": "0.51764706 0.49803922 0.61960784",
    "ANSIWhiteColor": "0.20784314 0.16470588 0.14509804",
    "ANSIBrightBlackColor": "0.75294118 0.67450980 0.64313725",
    "ANSIBrightRedColor": "0.65490196 0.31372549 0.27058824",
    "ANSIBrightGreenColor": "0.47843137 0.53725490 0.29019608",
    "ANSIBrightYellowColor": "0.80784314 0.58039216 0.24313725",
    "ANSIBrightBlueColor": "0.38431373 0.33333333 0.45490196",
    "ANSIBrightMagentaColor": "0.55294118 0.34901961 0.40784314",
    "ANSIBrightCyanColor": "0.51764706 0.49803922 0.61960784",
    "ANSIBrightWhiteColor": "0.14117647 0.10980392 0.09803922",
    "BackgroundColor": "0.93725490 0.91764706 0.90980392",
    "TextColor": "0.27843137 0.21568627 0.19215686",
    "TextBoldColor": "0.27843137 0.21568627 0.19215686",
    "CursorColor": "0.27843137 0.21568627 0.19215686",
    "SelectionColor": "0.81568627 0.75686275 0.73333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Terracotta"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Terracotta.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
