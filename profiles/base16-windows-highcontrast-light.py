#!/usr/bin/python3
# Windows High Contrast Light for macOS Terminal
# License: MIT
# Scheme author: Fergus Collins (https://github.com/ferguscollins)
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
    "ANSIBlackColor": "0.90980392 0.90980392 0.90980392",
    "ANSIRedColor": "0.50196078 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.50196078 0.00000000",
    "ANSIYellowColor": "0.50196078 0.50196078 0.00000000",
    "ANSIBlueColor": "0.00000000 0.00000000 0.50196078",
    "ANSIMagentaColor": "0.50196078 0.00000000 0.50196078",
    "ANSICyanColor": "0.00000000 0.50196078 0.50196078",
    "ANSIWhiteColor": "0.16470588 0.16470588 0.16470588",
    "ANSIBrightBlackColor": "0.75294118 0.75294118 0.75294118",
    "ANSIBrightRedColor": "0.50196078 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.50196078 0.00000000",
    "ANSIBrightYellowColor": "0.50196078 0.50196078 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 0.50196078",
    "ANSIBrightMagentaColor": "0.50196078 0.00000000 0.50196078",
    "ANSIBrightCyanColor": "0.00000000 0.50196078 0.50196078",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.98823529 0.98823529 0.98823529",
    "TextColor": "0.32941176 0.32941176 0.32941176",
    "TextBoldColor": "0.32941176 0.32941176 0.32941176",
    "CursorColor": "0.32941176 0.32941176 0.32941176",
    "SelectionColor": "0.83137255 0.83137255 0.83137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Windows High Contrast Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Windows High Contrast Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
