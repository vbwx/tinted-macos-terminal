#!/usr/bin/python3
# Chalkboard for macOS Terminal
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
    "ANSIRedColor": "0.76470588 0.45098039 0.44705882",
    "ANSIGreenColor": "0.44705882 0.76470588 0.45098039",
    "ANSIYellowColor": "0.66666667 0.66666667 0.85882353",
    "ANSIBlueColor": "0.45098039 0.44705882 0.76470588",
    "ANSIMagentaColor": "0.76470588 0.44705882 0.76078431",
    "ANSICyanColor": "0.44705882 0.76078431 0.76470588",
    "ANSIWhiteColor": "0.85098039 0.85098039 0.85098039",
    "ANSIBrightBlackColor": "0.35686275 0.35686275 0.35686275",
    "ANSIBrightRedColor": "0.85882353 0.66666667 0.66666667",
    "ANSIBrightGreenColor": "0.66666667 0.85882353 0.66666667",
    "ANSIBrightYellowColor": "0.85490196 0.85882353 0.66666667",
    "ANSIBrightBlueColor": "0.66666667 0.66666667 0.85882353",
    "ANSIBrightMagentaColor": "0.85882353 0.66666667 0.85490196",
    "ANSIBrightCyanColor": "0.66666667 0.85490196 0.85882353",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16078431 0.14901961 0.18431373",
    "TextColor": "0.68627451 0.68627451 0.68627451",
    "TextBoldColor": "0.68627451 0.68627451 0.68627451",
    "CursorColor": "0.68627451 0.68627451 0.68627451",
    "SelectionColor": "0.19607843 0.19607843 0.19607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Chalkboard"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Chalkboard.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
