#!/usr/bin/python3
# Catppuccin Mocha for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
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
    "ANSIBlackColor": "0.09411765 0.09411765 0.14509804",
    "ANSIRedColor": "0.95294118 0.54509804 0.65882353",
    "ANSIGreenColor": "0.65098039 0.89019608 0.63137255",
    "ANSIYellowColor": "0.97647059 0.88627451 0.68627451",
    "ANSIBlueColor": "0.53725490 0.70588235 0.98039216",
    "ANSIMagentaColor": "0.79607843 0.65098039 0.96862745",
    "ANSICyanColor": "0.58039216 0.88627451 0.83529412",
    "ANSIWhiteColor": "0.96078431 0.87843137 0.86274510",
    "ANSIBrightBlackColor": "0.27058824 0.27843137 0.35294118",
    "ANSIBrightRedColor": "0.95294118 0.54509804 0.65882353",
    "ANSIBrightGreenColor": "0.65098039 0.89019608 0.63137255",
    "ANSIBrightYellowColor": "0.97647059 0.88627451 0.68627451",
    "ANSIBrightBlueColor": "0.53725490 0.70588235 0.98039216",
    "ANSIBrightMagentaColor": "0.79607843 0.65098039 0.96862745",
    "ANSIBrightCyanColor": "0.58039216 0.88627451 0.83529412",
    "ANSIBrightWhiteColor": "0.70588235 0.74509804 0.99607843",
    "BackgroundColor": "0.11764706 0.11764706 0.18039216",
    "TextColor": "0.80392157 0.83921569 0.95686275",
    "TextBoldColor": "0.80392157 0.83921569 0.95686275",
    "CursorColor": "0.80392157 0.83921569 0.95686275",
    "SelectionColor": "0.19215686 0.19607843 0.26666667"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Catppuccin Mocha"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Catppuccin Mocha.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
