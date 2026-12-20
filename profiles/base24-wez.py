#!/usr/bin/python3
# Wez for macOS Terminal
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
    "ANSIRedColor": "0.80000000 0.33333333 0.33333333",
    "ANSIGreenColor": "0.33333333 0.80000000 0.33333333",
    "ANSIYellowColor": "0.33333333 0.33333333 1.00000000",
    "ANSIBlueColor": "0.32941176 0.33333333 0.79607843",
    "ANSIMagentaColor": "0.80000000 0.33333333 0.80000000",
    "ANSICyanColor": "0.47843137 0.79215686 0.79215686",
    "ANSIWhiteColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightBlackColor": "0.44705882 0.44705882 0.44705882",
    "ANSIBrightRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIBrightGreenColor": "0.33333333 1.00000000 0.33333333",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.33333333",
    "ANSIBrightBlueColor": "0.33333333 0.33333333 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSIBrightCyanColor": "0.33333333 1.00000000 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.68235294 0.68235294 0.68235294",
    "TextBoldColor": "0.68235294 0.68235294 0.68235294",
    "CursorColor": "0.68235294 0.68235294 0.68235294",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Wez"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Wez.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
