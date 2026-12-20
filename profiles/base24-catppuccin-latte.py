#!/usr/bin/python3
# Catppuccin Latte for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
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
    "ANSIBlackColor": "0.90196078 0.91372549 0.93725490",
    "ANSIRedColor": "0.82352941 0.05882353 0.22352941",
    "ANSIGreenColor": "0.25098039 0.62745098 0.16862745",
    "ANSIYellowColor": "0.87450980 0.55686275 0.11372549",
    "ANSIBlueColor": "0.11764706 0.40000000 0.96078431",
    "ANSIMagentaColor": "0.53333333 0.22352941 0.93725490",
    "ANSICyanColor": "0.09019608 0.57254902 0.60000000",
    "ANSIWhiteColor": "0.86274510 0.54117647 0.47058824",
    "ANSIBrightBlackColor": "0.73725490 0.75294118 0.80000000",
    "ANSIBrightRedColor": "0.90196078 0.27058824 0.32549020",
    "ANSIBrightGreenColor": "0.25098039 0.62745098 0.16862745",
    "ANSIBrightYellowColor": "0.86274510 0.54117647 0.47058824",
    "ANSIBrightBlueColor": "0.12549020 0.62352941 0.70980392",
    "ANSIBrightMagentaColor": "0.91764706 0.46274510 0.79607843",
    "ANSIBrightCyanColor": "0.01568627 0.64705882 0.89803922",
    "ANSIBrightWhiteColor": "0.44705882 0.52941176 0.99215686",
    "BackgroundColor": "0.93725490 0.94509804 0.96078431",
    "TextColor": "0.29803922 0.30980392 0.41176471",
    "TextBoldColor": "0.29803922 0.30980392 0.41176471",
    "CursorColor": "0.29803922 0.30980392 0.41176471",
    "SelectionColor": "0.80000000 0.81568627 0.85490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Catppuccin Latte"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Catppuccin Latte.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
