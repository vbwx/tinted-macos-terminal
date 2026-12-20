#!/usr/bin/python3
# OceanicNext for macOS Terminal
# License: MIT
# Scheme author: https://github.com/voronianski/oceanic-next-color-scheme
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
    "ANSIBlackColor": "0.20392157 0.23921569 0.27450980",
    "ANSIRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIGreenColor": "0.60000000 0.78039216 0.58039216",
    "ANSIYellowColor": "0.98039216 0.78431373 0.38823529",
    "ANSIBlueColor": "0.40000000 0.60000000 0.80000000",
    "ANSIMagentaColor": "0.77254902 0.58039216 0.77254902",
    "ANSICyanColor": "0.37254902 0.70196078 0.70196078",
    "ANSIWhiteColor": "0.80392157 0.82745098 0.87058824",
    "ANSIBrightBlackColor": "0.39607843 0.45098039 0.49411765",
    "ANSIBrightRedColor": "0.92549020 0.37254902 0.40392157",
    "ANSIBrightGreenColor": "0.60000000 0.78039216 0.58039216",
    "ANSIBrightYellowColor": "0.98039216 0.78431373 0.38823529",
    "ANSIBrightBlueColor": "0.40000000 0.60000000 0.80000000",
    "ANSIBrightMagentaColor": "0.77254902 0.58039216 0.77254902",
    "ANSIBrightCyanColor": "0.37254902 0.70196078 0.70196078",
    "ANSIBrightWhiteColor": "0.84705882 0.87058824 0.91372549",
    "BackgroundColor": "0.10588235 0.16862745 0.20392157",
    "TextColor": "0.75294118 0.77254902 0.80784314",
    "TextBoldColor": "0.75294118 0.77254902 0.80784314",
    "CursorColor": "0.75294118 0.77254902 0.80784314",
    "SelectionColor": "0.30980392 0.35686275 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "OceanicNext"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "OceanicNext.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
