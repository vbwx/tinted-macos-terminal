#!/usr/bin/python3
# Red Planet for macOS Terminal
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
    "ANSIBlackColor": "0.12549020 0.12156863 0.12156863",
    "ANSIRedColor": "0.54901961 0.20392157 0.19607843",
    "ANSIGreenColor": "0.44705882 0.50980392 0.44313725",
    "ANSIYellowColor": "0.37647059 0.50980392 0.49411765",
    "ANSIBlueColor": "0.41176471 0.50196078 0.61960784",
    "ANSIMagentaColor": "0.53725490 0.39215686 0.57254902",
    "ANSICyanColor": "0.35686275 0.51372549 0.56470588",
    "ANSIWhiteColor": "0.72549020 0.66666667 0.60000000",
    "ANSIBrightBlackColor": "0.48235294 0.46666667 0.45098039",
    "ANSIBrightRedColor": "0.70980392 0.32156863 0.25882353",
    "ANSIBrightGreenColor": "0.52549020 0.60000000 0.52156863",
    "ANSIBrightYellowColor": "0.92156863 0.92156863 0.56862745",
    "ANSIBrightBlueColor": "0.37647059 0.50980392 0.49411765",
    "ANSIBrightMagentaColor": "0.87058824 0.28235294 0.45098039",
    "ANSIBrightCyanColor": "0.21960784 0.67843137 0.84705882",
    "ANSIBrightWhiteColor": "0.83921569 0.74901961 0.72156863",
    "BackgroundColor": "0.13333333 0.13333333 0.13333333",
    "TextColor": "0.64313725 0.60000000 0.54901961",
    "TextBoldColor": "0.64313725 0.60000000 0.54901961",
    "CursorColor": "0.64313725 0.60000000 0.54901961",
    "SelectionColor": "0.40392157 0.40392157 0.40392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Red Planet"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Red Planet.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
