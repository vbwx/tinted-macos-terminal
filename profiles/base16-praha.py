#!/usr/bin/python3
# Praha for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.16470588 0.16470588 0.16470588",
    "ANSIRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIGreenColor": "0.72156863 0.90196078 0.62745098",
    "ANSIYellowColor": "1.00000000 0.89411765 0.63921569",
    "ANSIBlueColor": "0.74117647 0.57647059 0.97647059",
    "ANSIMagentaColor": "1.00000000 0.60392157 0.63529412",
    "ANSICyanColor": "0.54509804 0.91372549 0.99215686",
    "ANSIWhiteColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.38431373 0.44705882 0.64313725",
    "ANSIBrightRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIBrightGreenColor": "0.72156863 0.90196078 0.62745098",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.63921569",
    "ANSIBrightBlueColor": "0.74117647 0.57647059 0.97647059",
    "ANSIBrightMagentaColor": "1.00000000 0.60392157 0.63529412",
    "ANSIBrightCyanColor": "0.54509804 0.91372549 0.99215686",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.10196078 0.10196078 0.10196078",
    "TextColor": "1.00000000 1.00000000 1.00000000",
    "TextBoldColor": "1.00000000 1.00000000 1.00000000",
    "CursorColor": "1.00000000 1.00000000 1.00000000",
    "SelectionColor": "0.20784314 0.20784314 0.20784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Praha"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Praha.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
