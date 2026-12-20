#!/usr/bin/python3
# Swamp Light for macOS Terminal
# License: MIT
# Scheme author: Masroof Maindak (https://github.com/masroof-maindak)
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
    "ANSIBlackColor": "0.86666667 0.80784314 0.73725490",
    "ANSIRedColor": "0.81568627 0.59215686 0.00000000",
    "ANSIGreenColor": "0.56470588 0.55294118 0.41568627",
    "ANSIYellowColor": "0.60000000 0.20000000 0.20000000",
    "ANSIBlueColor": "0.74901961 0.47450980 0.47450980",
    "ANSIMagentaColor": "0.61960784 0.33333333 0.50588235",
    "ANSICyanColor": "0.81568627 0.59215686 0.00000000",
    "ANSIWhiteColor": "0.47058824 0.40000000 0.32549020",
    "ANSIBrightBlackColor": "0.70980392 0.64313725 0.57254902",
    "ANSIBrightRedColor": "0.81568627 0.59215686 0.00000000",
    "ANSIBrightGreenColor": "0.56470588 0.55294118 0.41568627",
    "ANSIBrightYellowColor": "0.60000000 0.20000000 0.20000000",
    "ANSIBrightBlueColor": "0.74901961 0.47450980 0.47450980",
    "ANSIBrightMagentaColor": "0.61960784 0.33333333 0.50588235",
    "ANSIBrightCyanColor": "0.81568627 0.59215686 0.00000000",
    "ANSIBrightWhiteColor": "0.54901961 0.48235294 0.40784314",
    "BackgroundColor": "0.94509804 0.89019608 0.81960784",
    "TextColor": "0.39215686 0.31764706 0.24313725",
    "TextBoldColor": "0.39215686 0.31764706 0.24313725",
    "CursorColor": "0.39215686 0.31764706 0.24313725",
    "SelectionColor": "0.78823529 0.72549020 0.65490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Swamp Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Swamp Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
