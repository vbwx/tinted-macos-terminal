#!/usr/bin/python3
# Shades of Purple for macOS Terminal
# License: MIT
# Scheme author: Iolar Demartini Junior (http://github.com/demartini), based on Shades of Purple Theme (https://github.com/ahmadawais/shades-of-purple-vscode)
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
    "ANSIBlackColor": "0.26274510 0.83137255 0.14901961",
    "ANSIRedColor": "0.85098039 0.01568627 0.16078431",
    "ANSIGreenColor": "0.22745098 0.85098039 0.00000000",
    "ANSIYellowColor": "1.00000000 0.90588235 0.00000000",
    "ANSIBlueColor": "0.41176471 0.26274510 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.17254902 0.43921569",
    "ANSICyanColor": "0.00000000 0.77254902 0.78039216",
    "ANSIWhiteColor": "1.00000000 0.46666667 1.00000000",
    "ANSIBrightBlackColor": "0.50196078 0.50196078 0.50196078",
    "ANSIBrightRedColor": "0.85098039 0.01568627 0.16078431",
    "ANSIBrightGreenColor": "0.22745098 0.85098039 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 0.90588235 0.00000000",
    "ANSIBrightBlueColor": "0.41176471 0.26274510 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.17254902 0.43921569",
    "ANSIBrightCyanColor": "0.00000000 0.77254902 0.78039216",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.11764706 0.11764706 0.24705882",
    "TextColor": "0.78039216 0.78039216 0.78039216",
    "TextBoldColor": "0.78039216 0.78039216 0.78039216",
    "CursorColor": "0.78039216 0.78039216 0.78039216",
    "SelectionColor": "0.94509804 0.81568627 0.00000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Shades of Purple"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Shades of Purple.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
