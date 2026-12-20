#!/usr/bin/python3
# Oxocarbon Light for macOS Terminal
# License: MIT
# Scheme author: shaunsingh/IBM, Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.86666667 0.88235294 0.90196078",
    "ANSIRedColor": "1.00000000 0.49411765 0.71372549",
    "ANSIGreenColor": "0.25882353 0.74509804 0.39607843",
    "ANSIYellowColor": "1.00000000 0.43529412 0.00000000",
    "ANSIBlueColor": "0.05882353 0.38431373 0.99607843",
    "ANSIMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSICyanColor": "0.40392157 0.22745098 0.71764706",
    "ANSIWhiteColor": "0.23921569 0.27450980 0.32156863",
    "ANSIBrightBlackColor": "0.63137255 0.67450980 0.72941176",
    "ANSIBrightRedColor": "1.00000000 0.49411765 0.71372549",
    "ANSIBrightGreenColor": "0.25882353 0.74509804 0.39607843",
    "ANSIBrightYellowColor": "1.00000000 0.43529412 0.00000000",
    "ANSIBrightBlueColor": "0.05882353 0.38431373 0.99607843",
    "ANSIBrightMagentaColor": "0.74509804 0.58431373 1.00000000",
    "ANSIBrightCyanColor": "0.40392157 0.22745098 0.71764706",
    "ANSIBrightWhiteColor": "0.15294118 0.17647059 0.20784314",
    "BackgroundColor": "0.94901961 0.95686275 0.97254902",
    "TextColor": "0.32156863 0.37254902 0.43921569",
    "TextBoldColor": "0.32156863 0.37254902 0.43921569",
    "CursorColor": "0.32156863 0.37254902 0.43921569",
    "SelectionColor": "0.74509804 0.77647059 0.81176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Oxocarbon Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Oxocarbon Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
