#!/usr/bin/python3
# Linux VT for macOS Terminal
# License: MIT
# Scheme author: j-c-m (https://github.com/j-c-m/)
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
    "ANSIBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIRedColor": "0.66666667 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.66666667 0.00000000",
    "ANSIYellowColor": "1.00000000 1.00000000 0.33333333",
    "ANSIBlueColor": "0.33333333 0.33333333 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSICyanColor": "0.00000000 0.66666667 0.66666667",
    "ANSIWhiteColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightBlackColor": "0.33333333 0.33333333 0.33333333",
    "ANSIBrightRedColor": "0.66666667 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.66666667 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.33333333",
    "ANSIBrightBlueColor": "0.33333333 0.33333333 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSIBrightCyanColor": "0.00000000 0.66666667 0.66666667",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.66666667 0.66666667 0.66666667",
    "TextBoldColor": "0.66666667 0.66666667 0.66666667",
    "CursorColor": "0.66666667 0.66666667 0.66666667",
    "SelectionColor": "0.26666667 0.26666667 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Linux VT"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Linux VT.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
