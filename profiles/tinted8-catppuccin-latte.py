#!/usr/bin/python3
# Catppuccin Latte for macOS Terminal
# License: MIT
# Scheme author: https://github.com/catppuccin/catppuccin
# Scheme system: tinted8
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/tinted8")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.29803923 0.30980393 0.41176474",
    "ANSIRedColor": "0.82352948 0.05882353 0.22352943",
    "ANSIGreenColor": "0.25098041 0.62745100 0.16862746",
    "ANSIYellowColor": "0.87450987 0.55686277 0.11372550",
    "ANSIBlueColor": "0.11764707 0.40000004 0.96078438",
    "ANSIMagentaColor": "0.53333336 0.22352943 0.93725497",
    "ANSICyanColor": "0.09019608 0.57254905 0.60000002",
    "ANSIWhiteColor": "0.86274517 0.87843144 0.90980399",
    "ANSIBrightBlackColor": "0.42352945 0.43529415 0.52156866",
    "ANSIBrightRedColor": "0.97254908 0.14901961 0.32549021",
    "ANSIBrightGreenColor": "0.32549021 0.81960791 0.21960786",
    "ANSIBrightYellowColor": "0.93333340 0.66666669 0.29411766",
    "ANSIBrightBlueColor": "0.34901962 0.55686277 0.97254908",
    "ANSIBrightMagentaColor": "0.66666669 0.44705886 0.95686281",
    "ANSIBrightCyanColor": "0.09411766 0.79607850 0.83529419",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "  ",
    "TextColor": "  ",
    "TextBoldColor": "  ",
    "CursorColor": "0.86274517 0.87843144 0.90980399",
    "SelectionColor": "0.71372551 0.74901962 0.81960791"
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
