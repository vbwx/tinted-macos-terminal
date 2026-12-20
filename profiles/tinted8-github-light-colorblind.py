#!/usr/bin/python3
# Github Light Colorblind for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming)
# Scheme system: tinted8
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/tinted8")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.12156864 0.13725491 0.15686275",
    "ANSIRedColor": "0.73725492 0.29803923 0.00000000",
    "ANSIGreenColor": "0.01960784 0.31372550 0.68235296",
    "ANSIYellowColor": "0.30196080 0.17647059 0.00000000",
    "ANSIBlueColor": "0.03529412 0.41176474 0.85490203",
    "ANSIMagentaColor": "0.50980395 0.31372550 0.87450987",
    "ANSICyanColor": "0.10588236 0.48627454 0.51372552",
    "ANSIWhiteColor": "0.34901962 0.38823533 0.43137258",
    "ANSIBrightBlackColor": "0.22352943 0.24705884 0.27450982",
    "ANSIBrightRedColor": "0.58431375 0.21960786 0.00000000",
    "ANSIBrightGreenColor": "0.03529412 0.41176474 0.85490203",
    "ANSIBrightYellowColor": "0.38823533 0.23529413 0.00392157",
    "ANSIBrightBlueColor": "0.12941177 0.54509807 1.00000000",
    "ANSIBrightMagentaColor": "0.64313728 0.45882356 0.97647065",
    "ANSIBrightCyanColor": "0.19215688 0.57254905 0.66666669",
    "ANSIBrightWhiteColor": "0.50588238 0.54509807 0.59607846",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "1.00000000 1.00000000 1.00000000",
    "SelectionColor": "0.23921570 0.27058825 0.29803923"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Light Colorblind"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Light Colorblind.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
