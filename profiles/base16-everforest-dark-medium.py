#!/usr/bin/python3
# Everforest Dark Medium for macOS Terminal
# License: MIT
# Scheme author: Sainnhe Park (https://github.com/sainnhe)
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
    "ANSIBlackColor": "0.20392157 0.24705882 0.26666667",
    "ANSIRedColor": "0.90196078 0.49411765 0.50196078",
    "ANSIGreenColor": "0.65490196 0.75294118 0.50196078",
    "ANSIYellowColor": "0.85882353 0.73725490 0.49803922",
    "ANSIBlueColor": "0.49803922 0.73333333 0.70196078",
    "ANSIMagentaColor": "0.83921569 0.60000000 0.71372549",
    "ANSICyanColor": "0.51372549 0.75294118 0.57254902",
    "ANSIWhiteColor": "0.61568627 0.66274510 0.62745098",
    "ANSIBrightBlackColor": "0.27843137 0.32156863 0.34509804",
    "ANSIBrightRedColor": "0.90196078 0.49411765 0.50196078",
    "ANSIBrightGreenColor": "0.65490196 0.75294118 0.50196078",
    "ANSIBrightYellowColor": "0.85882353 0.73725490 0.49803922",
    "ANSIBrightBlueColor": "0.49803922 0.73333333 0.70196078",
    "ANSIBrightMagentaColor": "0.83921569 0.60000000 0.71372549",
    "ANSIBrightCyanColor": "0.51372549 0.75294118 0.57254902",
    "ANSIBrightWhiteColor": "0.82745098 0.77647059 0.66666667",
    "BackgroundColor": "0.17647059 0.20784314 0.23137255",
    "TextColor": "0.52156863 0.57254902 0.53725490",
    "TextBoldColor": "0.52156863 0.57254902 0.53725490",
    "CursorColor": "0.52156863 0.57254902 0.53725490",
    "SelectionColor": "0.23921569 0.28235294 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Everforest Dark Medium"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Everforest Dark Medium.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
