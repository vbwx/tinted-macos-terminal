#!/usr/bin/python3
# Qualia for macOS Terminal
# License: MIT
# Scheme author: isaacwhanson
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
    "ANSIBlackColor": "0.27058824 0.27058824 0.27058824",
    "ANSIRedColor": "0.93725490 0.65098039 0.63529412",
    "ANSIGreenColor": "0.50196078 0.78823529 0.56470588",
    "ANSIYellowColor": "0.90196078 0.63921569 0.86274510",
    "ANSIBlueColor": "0.31372549 0.79215686 0.80392157",
    "ANSIMagentaColor": "0.87843137 0.68627451 0.52156863",
    "ANSICyanColor": "0.78431373 0.78431373 0.45490196",
    "ANSIWhiteColor": "0.75294118 0.75294118 0.75294118",
    "ANSIBrightBlackColor": "0.27058824 0.27058824 0.27058824",
    "ANSIBrightRedColor": "0.93725490 0.65098039 0.63529412",
    "ANSIBrightGreenColor": "0.50196078 0.78823529 0.56470588",
    "ANSIBrightYellowColor": "0.90196078 0.63921569 0.86274510",
    "ANSIBrightBlueColor": "0.31372549 0.79215686 0.80392157",
    "ANSIBrightMagentaColor": "0.87843137 0.68627451 0.52156863",
    "ANSIBrightCyanColor": "0.78431373 0.78431373 0.45490196",
    "ANSIBrightWhiteColor": "0.27058824 0.27058824 0.27058824",
    "BackgroundColor": "0.06274510 0.06274510 0.06274510",
    "TextColor": "0.75294118 0.75294118 0.75294118",
    "TextBoldColor": "0.75294118 0.75294118 0.75294118",
    "CursorColor": "0.75294118 0.75294118 0.75294118",
    "SelectionColor": "0.27058824 0.27058824 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Qualia"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Qualia.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
