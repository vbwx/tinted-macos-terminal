#!/usr/bin/python3
# Tango Half Adapted for macOS Terminal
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
    "ANSIBlackColor": "0.94509804 0.94509804 0.94509804",
    "ANSIRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.29803922 0.76470588 0.00000000",
    "ANSIYellowColor": "0.88627451 0.74901961 0.00000000",
    "ANSIBlueColor": "0.00000000 0.55294118 0.96078431",
    "ANSIMagentaColor": "0.65882353 0.41960784 0.69803922",
    "ANSICyanColor": "0.00000000 0.74117647 0.76470588",
    "ANSIWhiteColor": "0.19607843 0.19607843 0.19607843",
    "ANSIBrightBlackColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.07058824",
    "ANSIBrightGreenColor": "0.54117647 0.96470588 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 0.92156863 0.00000000",
    "ANSIBrightBlueColor": "0.45882353 0.74509804 1.00000000",
    "ANSIBrightMagentaColor": "0.84313725 0.59607843 0.81568627",
    "ANSIBrightCyanColor": "0.00000000 0.96470588 0.98039216",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.99607843 1.00000000 1.00000000",
    "TextColor": "0.30980392 0.30980392 0.30980392",
    "TextBoldColor": "0.30980392 0.30980392 0.30980392",
    "CursorColor": "0.30980392 0.30980392 0.30980392",
    "SelectionColor": "0.86274510 0.86274510 0.86274510"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tango Half Adapted"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tango Half Adapted.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
