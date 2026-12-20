#!/usr/bin/python3
# Ocean for macOS Terminal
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
    "ANSIBlackColor": "0.20392157 0.23921569 0.27450980",
    "ANSIRedColor": "0.74901961 0.38039216 0.41568627",
    "ANSIGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIYellowColor": "0.92156863 0.79607843 0.54509804",
    "ANSIBlueColor": "0.56078431 0.63137255 0.70196078",
    "ANSIMagentaColor": "0.70588235 0.55686275 0.67843137",
    "ANSICyanColor": "0.58823529 0.70980392 0.70588235",
    "ANSIWhiteColor": "0.87450980 0.88235294 0.90980392",
    "ANSIBrightBlackColor": "0.39607843 0.45098039 0.49411765",
    "ANSIBrightRedColor": "0.74901961 0.38039216 0.41568627",
    "ANSIBrightGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIBrightYellowColor": "0.92156863 0.79607843 0.54509804",
    "ANSIBrightBlueColor": "0.56078431 0.63137255 0.70196078",
    "ANSIBrightMagentaColor": "0.70588235 0.55686275 0.67843137",
    "ANSIBrightCyanColor": "0.58823529 0.70980392 0.70588235",
    "ANSIBrightWhiteColor": "0.93725490 0.94509804 0.96078431",
    "BackgroundColor": "0.16862745 0.18823529 0.23137255",
    "TextColor": "0.75294118 0.77254902 0.80784314",
    "TextBoldColor": "0.75294118 0.77254902 0.80784314",
    "CursorColor": "0.75294118 0.77254902 0.80784314",
    "SelectionColor": "0.30980392 0.35686275 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ocean"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ocean.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
