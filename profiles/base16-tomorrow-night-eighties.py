#!/usr/bin/python3
# Tomorrow Night Eighties for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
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
    "ANSIBlackColor": "0.22352941 0.22352941 0.22352941",
    "ANSIRedColor": "0.94901961 0.46666667 0.47843137",
    "ANSIGreenColor": "0.60000000 0.80000000 0.60000000",
    "ANSIYellowColor": "1.00000000 0.80000000 0.40000000",
    "ANSIBlueColor": "0.40000000 0.60000000 0.80000000",
    "ANSIMagentaColor": "0.80000000 0.60000000 0.80000000",
    "ANSICyanColor": "0.40000000 0.80000000 0.80000000",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.60000000 0.60000000 0.60000000",
    "ANSIBrightRedColor": "0.94901961 0.46666667 0.47843137",
    "ANSIBrightGreenColor": "0.60000000 0.80000000 0.60000000",
    "ANSIBrightYellowColor": "1.00000000 0.80000000 0.40000000",
    "ANSIBrightBlueColor": "0.40000000 0.60000000 0.80000000",
    "ANSIBrightMagentaColor": "0.80000000 0.60000000 0.80000000",
    "ANSIBrightCyanColor": "0.40000000 0.80000000 0.80000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.17647059 0.17647059 0.17647059",
    "TextColor": "0.80000000 0.80000000 0.80000000",
    "TextBoldColor": "0.80000000 0.80000000 0.80000000",
    "CursorColor": "0.80000000 0.80000000 0.80000000",
    "SelectionColor": "0.31764706 0.31764706 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tomorrow Night Eighties"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tomorrow Night Eighties.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
