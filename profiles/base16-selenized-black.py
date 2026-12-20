#!/usr/bin/python3
# selenized-black for macOS Terminal
# License: MIT
# Scheme author: Jan Warchol (https://github.com/jan-warchol/selenized) / adapted to base16 by ali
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
    "ANSIBlackColor": "0.14509804 0.14509804 0.14509804",
    "ANSIRedColor": "0.92941176 0.29019608 0.27450980",
    "ANSIGreenColor": "0.43921569 0.70588235 0.20000000",
    "ANSIYellowColor": "0.85882353 0.70196078 0.17647059",
    "ANSIBlueColor": "0.21176471 0.54117647 0.92156863",
    "ANSIMagentaColor": "0.64705882 0.50196078 0.88627451",
    "ANSICyanColor": "0.24705882 0.77254902 0.71764706",
    "ANSIWhiteColor": "0.87058824 0.87058824 0.87058824",
    "ANSIBrightBlackColor": "0.46666667 0.46666667 0.46666667",
    "ANSIBrightRedColor": "0.92941176 0.29019608 0.27450980",
    "ANSIBrightGreenColor": "0.43921569 0.70588235 0.20000000",
    "ANSIBrightYellowColor": "0.85882353 0.70196078 0.17647059",
    "ANSIBrightBlueColor": "0.21176471 0.54117647 0.92156863",
    "ANSIBrightMagentaColor": "0.64705882 0.50196078 0.88627451",
    "ANSIBrightCyanColor": "0.24705882 0.77254902 0.71764706",
    "ANSIBrightWhiteColor": "0.87058824 0.87058824 0.87058824",
    "BackgroundColor": "0.09411765 0.09411765 0.09411765",
    "TextColor": "0.72549020 0.72549020 0.72549020",
    "TextBoldColor": "0.72549020 0.72549020 0.72549020",
    "CursorColor": "0.72549020 0.72549020 0.72549020",
    "SelectionColor": "0.23137255 0.23137255 0.23137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "selenized-black"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "selenized-black.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
