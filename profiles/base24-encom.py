#!/usr/bin/python3
# ENCOM for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.62352941 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.54509804 0.00000000",
    "ANSIYellowColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBlueColor": "0.00000000 0.50588235 1.00000000",
    "ANSIMagentaColor": "0.73725490 0.00000000 0.79215686",
    "ANSICyanColor": "0.00000000 0.54509804 0.54509804",
    "ANSIWhiteColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightBlackColor": "0.43137255 0.43137255 0.43137255",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.93333333 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.00000000 1.00000000",
    "ANSIBrightCyanColor": "0.00000000 0.80392157 0.80392157",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.63137255 0.63137255 0.63137255",
    "TextBoldColor": "0.63137255 0.63137255 0.63137255",
    "CursorColor": "0.63137255 0.63137255 0.63137255",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "ENCOM"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "ENCOM.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
