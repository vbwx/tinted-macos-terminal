#!/usr/bin/python3
# London for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.94509804 0.94509804 0.94509804",
    "ANSIRedColor": "0.20000000 0.20000000 0.20000000",
    "ANSIGreenColor": "0.26666667 0.26666667 0.26666667",
    "ANSIYellowColor": "0.33333333 0.33333333 0.33333333",
    "ANSIBlueColor": "0.40000000 0.40000000 0.40000000",
    "ANSIMagentaColor": "0.46666667 0.46666667 0.46666667",
    "ANSICyanColor": "0.53333333 0.53333333 0.53333333",
    "ANSIWhiteColor": "0.14117647 0.14117647 0.14117647",
    "ANSIBrightBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIBrightRedColor": "0.26666667 0.26666667 0.26666667",
    "ANSIBrightGreenColor": "0.33333333 0.33333333 0.33333333",
    "ANSIBrightYellowColor": "0.40000000 0.40000000 0.40000000",
    "ANSIBrightBlueColor": "0.46666667 0.46666667 0.46666667",
    "ANSIBrightMagentaColor": "0.53333333 0.53333333 0.53333333",
    "ANSIBrightCyanColor": "0.60000000 0.60000000 0.60000000",
    "ANSIBrightWhiteColor": "0.66666667 0.66666667 0.66666667",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.20000000 0.20000000 0.20000000",
    "TextBoldColor": "0.20000000 0.20000000 0.20000000",
    "CursorColor": "0.20000000 0.20000000 0.20000000",
    "SelectionColor": "0.90588235 0.90588235 0.90588235"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "London"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "London.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
