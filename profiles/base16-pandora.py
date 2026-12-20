#!/usr/bin/python3
# pandora for macOS Terminal
# License: MIT
# Scheme author: Cassandra Fox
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
    "ANSIBlackColor": "0.18431373 0.09411765 0.13725490",
    "ANSIRedColor": "0.69019608 0.04313725 0.41176471",
    "ANSIGreenColor": "0.61568627 0.87450980 0.41176471",
    "ANSIYellowColor": "1.00000000 0.80000000 0.00000000",
    "ANSIBlueColor": "0.00000000 0.50196078 0.50196078",
    "ANSIMagentaColor": "0.63529412 0.25098039 0.18823529",
    "ANSICyanColor": "0.44313725 0.29803922 0.65098039",
    "ANSIWhiteColor": "0.50588235 0.31372549 0.41568627",
    "ANSIBrightBlackColor": "1.00000000 0.74509804 0.89019608",
    "ANSIBrightRedColor": "0.69019608 0.04313725 0.41176471",
    "ANSIBrightGreenColor": "0.61568627 0.87450980 0.41176471",
    "ANSIBrightYellowColor": "1.00000000 0.80000000 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.50196078 0.50196078",
    "ANSIBrightMagentaColor": "0.63529412 0.25098039 0.18823529",
    "ANSIBrightCyanColor": "0.44313725 0.29803922 0.65098039",
    "ANSIBrightWhiteColor": "0.38823529 0.13333333 0.15294118",
    "BackgroundColor": "0.07450980 0.07058824 0.07450980",
    "TextColor": "0.94509804 0.36078431 0.60000000",
    "TextBoldColor": "0.94509804 0.36078431 0.60000000",
    "CursorColor": "0.94509804 0.36078431 0.60000000",
    "SelectionColor": "0.27843137 0.13333333 0.20392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "pandora"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "pandora.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
