#!/usr/bin/python3
# Nord for macOS Terminal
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
    "ANSIBlackColor": "0.18039216 0.20392159 0.25098041",
    "ANSIRedColor": "0.74901962 0.38039219 0.41568631",
    "ANSIGreenColor": "0.63921571 0.74509805 0.54901963",
    "ANSIYellowColor": "0.92156869 0.79607850 0.54509807",
    "ANSIBlueColor": "0.50588238 0.63137257 0.75686282",
    "ANSIMagentaColor": "0.70588237 0.55686277 0.67843139",
    "ANSICyanColor": "0.53333336 0.75294125 0.81568635",
    "ANSIWhiteColor": "0.89803928 0.91372555 0.94117653",
    "ANSIBrightBlackColor": "0.27450982 0.31764707 0.39607847",
    "ANSIBrightRedColor": "0.81960791 0.55294120 0.57647061",
    "ANSIBrightGreenColor": "0.76078439 0.83137262 0.70196080",
    "ANSIBrightYellowColor": "0.95686281 0.88627458 0.74901962",
    "ANSIBrightBlueColor": "0.66666669 0.75294125 0.83529419",
    "ANSIBrightMagentaColor": "0.80000007 0.70196080 0.78431380",
    "ANSIBrightCyanColor": "0.70588237 0.84313732 0.88235301",
    "ANSIBrightWhiteColor": "0.92549026 0.93725497 0.95686281",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.18039216 0.20392159 0.25098041",
    "SelectionColor": "0.27450982 0.31764707 0.39607847"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nord"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nord.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
