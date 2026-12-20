#!/usr/bin/python3
# XCode Dusk for macOS Terminal
# License: MIT
# Scheme author: Elsa Gonsiorowski (https://github.com/gonsie)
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
    "ANSIBlackColor": "0.23921569 0.25098039 0.28235294",
    "ANSIRedColor": "0.69803922 0.09411765 0.53725490",
    "ANSIGreenColor": "0.87450980 0.00000000 0.00784314",
    "ANSIYellowColor": "0.26274510 0.50980392 0.53333333",
    "ANSIBlueColor": "0.47450980 0.05490196 0.67843137",
    "ANSIMagentaColor": "0.69803922 0.09411765 0.53725490",
    "ANSICyanColor": "0.00000000 0.62745098 0.74509804",
    "ANSIWhiteColor": "0.66274510 0.66666667 0.68235294",
    "ANSIBrightBlackColor": "0.40784314 0.41568627 0.44313725",
    "ANSIBrightRedColor": "0.69803922 0.09411765 0.53725490",
    "ANSIBrightGreenColor": "0.87450980 0.00000000 0.00784314",
    "ANSIBrightYellowColor": "0.26274510 0.50980392 0.53333333",
    "ANSIBrightBlueColor": "0.47450980 0.05490196 0.67843137",
    "ANSIBrightMagentaColor": "0.69803922 0.09411765 0.53725490",
    "ANSIBrightCyanColor": "0.00000000 0.62745098 0.74509804",
    "ANSIBrightWhiteColor": "0.74509804 0.74901961 0.76078431",
    "BackgroundColor": "0.15686275 0.16862745 0.20784314",
    "TextColor": "0.57647059 0.58431373 0.60000000",
    "TextBoldColor": "0.57647059 0.58431373 0.60000000",
    "CursorColor": "0.57647059 0.58431373 0.60000000",
    "SelectionColor": "0.32549020 0.33333333 0.36470588"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "XCode Dusk"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "XCode Dusk.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
