#!/usr/bin/python3
# Builtin Pastel Dark for macOS Terminal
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
    "ANSIBlackColor": "0.30588235 0.30588235 0.30588235",
    "ANSIRedColor": "1.00000000 0.41960784 0.37647059",
    "ANSIGreenColor": "0.65490196 1.00000000 0.37647059",
    "ANSIYellowColor": "0.70980392 0.86274510 0.99607843",
    "ANSIBlueColor": "0.58823529 0.79215686 0.99215686",
    "ANSIMagentaColor": "1.00000000 0.45098039 0.99215686",
    "ANSICyanColor": "0.77647059 0.76862745 0.99215686",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.93333333",
    "ANSIBrightBlackColor": "0.59607843 0.59607843 0.59607843",
    "ANSIBrightRedColor": "1.00000000 0.71372549 0.69019608",
    "ANSIBrightGreenColor": "0.80784314 1.00000000 0.67058824",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.79607843",
    "ANSIBrightBlueColor": "0.70980392 0.86274510 0.99607843",
    "ANSIBrightMagentaColor": "1.00000000 0.61176471 0.99607843",
    "ANSIBrightCyanColor": "0.87450980 0.87450980 0.99607843",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.81960784 0.81960784 0.81960784",
    "TextBoldColor": "0.81960784 0.81960784 0.81960784",
    "CursorColor": "0.81960784 0.81960784 0.81960784",
    "SelectionColor": "0.48627451 0.48627451 0.48627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Builtin Pastel Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Builtin Pastel Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
