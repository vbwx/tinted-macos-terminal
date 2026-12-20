#!/usr/bin/python3
# Stella for macOS Terminal
# License: MIT
# Scheme author: Shrimpram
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
    "ANSIBlackColor": "0.21176471 0.16862745 0.28235294",
    "ANSIRedColor": "0.78039216 0.60000000 0.52941176",
    "ANSIGreenColor": "0.67450980 0.78039216 0.60784314",
    "ANSIYellowColor": "0.78039216 0.77647059 0.56862745",
    "ANSIBlueColor": "0.64705882 0.66666667 0.83137255",
    "ANSIMagentaColor": "0.77254902 0.58039216 1.00000000",
    "ANSICyanColor": "0.60784314 0.78039216 0.74901961",
    "ANSIWhiteColor": "0.70588235 0.64705882 0.78431373",
    "ANSIBrightBlackColor": "0.39607843 0.34901961 0.47058824",
    "ANSIBrightRedColor": "0.78039216 0.60000000 0.52941176",
    "ANSIBrightGreenColor": "0.67450980 0.78039216 0.60784314",
    "ANSIBrightYellowColor": "0.78039216 0.77647059 0.56862745",
    "ANSIBrightBlueColor": "0.64705882 0.66666667 0.83137255",
    "ANSIBrightMagentaColor": "0.77254902 0.58039216 1.00000000",
    "ANSIBrightCyanColor": "0.60784314 0.78039216 0.74901961",
    "ANSIBrightWhiteColor": "0.92156863 0.86274510 1.00000000",
    "BackgroundColor": "0.16862745 0.12941176 0.23529412",
    "TextColor": "0.60000000 0.54509804 0.67843137",
    "TextBoldColor": "0.60000000 0.54509804 0.67843137",
    "CursorColor": "0.60000000 0.54509804 0.67843137",
    "SelectionColor": "0.30196078 0.25490196 0.37647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Stella"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Stella.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
