#!/usr/bin/python3
# Darcula for macOS Terminal
# License: MIT
# Scheme author: jetbrains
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
    "ANSIBlackColor": "0.19607843 0.19607843 0.19607843",
    "ANSIRedColor": "0.30588235 0.67843137 0.89803922",
    "ANSIGreenColor": "0.41568627 0.52941176 0.34901961",
    "ANSIYellowColor": "0.73333333 0.70980392 0.16078431",
    "ANSIBlueColor": "0.59607843 0.46274510 0.66666667",
    "ANSIMagentaColor": "0.80000000 0.47058824 0.19607843",
    "ANSICyanColor": "0.38431373 0.59215686 0.33333333",
    "ANSIWhiteColor": "1.00000000 0.77647059 0.42745098",
    "ANSIBrightBlackColor": "0.37647059 0.38823529 0.40000000",
    "ANSIBrightRedColor": "0.30588235 0.67843137 0.89803922",
    "ANSIBrightGreenColor": "0.41568627 0.52941176 0.34901961",
    "ANSIBrightYellowColor": "0.73333333 0.70980392 0.16078431",
    "ANSIBrightBlueColor": "0.59607843 0.46274510 0.66666667",
    "ANSIBrightMagentaColor": "0.80000000 0.47058824 0.19607843",
    "ANSIBrightCyanColor": "0.38431373 0.59215686 0.33333333",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16862745 0.16862745 0.16862745",
    "TextColor": "0.66274510 0.71764706 0.77647059",
    "TextBoldColor": "0.66274510 0.71764706 0.77647059",
    "CursorColor": "0.66274510 0.71764706 0.77647059",
    "SelectionColor": "0.19607843 0.19607843 0.19607843"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Darcula"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Darcula.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
