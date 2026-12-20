#!/usr/bin/python3
# Github Light High Contrast for macOS Terminal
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
    "ANSIBlackColor": "0.00392157 0.01568628 0.03529412",
    "ANSIRedColor": "0.62745100 0.06666667 0.12156864",
    "ANSIGreenColor": "0.00784314 0.29803923 0.10196079",
    "ANSIYellowColor": "0.24705884 0.13333334 0.00000000",
    "ANSIBlueColor": "0.01176471 0.28627452 0.70588237",
    "ANSIMagentaColor": "0.38431376 0.17254902 0.73725492",
    "ANSICyanColor": "0.10588236 0.48627454 0.51372552",
    "ANSIWhiteColor": "0.34901962 0.38823533 0.43137258",
    "ANSIBrightBlackColor": "0.22352943 0.24705884 0.27450982",
    "ANSIBrightRedColor": "0.52549022 0.02352941 0.11372550",
    "ANSIBrightGreenColor": "0.01960784 0.36470589 0.12549020",
    "ANSIBrightYellowColor": "0.30588236 0.17254902 0.00000000",
    "ANSIBrightBlueColor": "0.06666667 0.40784317 0.89019614",
    "ANSIBrightMagentaColor": "0.51764709 0.29019609 0.90588242",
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

profile["name"] = "Github Light High Contrast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Light High Contrast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
