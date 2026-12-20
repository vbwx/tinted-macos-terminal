#!/usr/bin/python3
# Everforest Dark Hard for macOS Terminal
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
    "ANSIBlackColor": "0.18039216 0.21960784 0.23529412",
    "ANSIRedColor": "0.90196078 0.49411765 0.50196078",
    "ANSIGreenColor": "0.65490196 0.75294118 0.50196078",
    "ANSIYellowColor": "0.85882353 0.73725490 0.49803922",
    "ANSIBlueColor": "0.49803922 0.73333333 0.70196078",
    "ANSIMagentaColor": "0.83921569 0.60000000 0.71372549",
    "ANSICyanColor": "0.51372549 0.75294118 0.57254902",
    "ANSIWhiteColor": "0.92941176 0.91764706 0.85490196",
    "ANSIBrightBlackColor": "0.52156863 0.57254902 0.53725490",
    "ANSIBrightRedColor": "0.90196078 0.49411765 0.50196078",
    "ANSIBrightGreenColor": "0.65490196 0.75294118 0.50196078",
    "ANSIBrightYellowColor": "0.85882353 0.73725490 0.49803922",
    "ANSIBrightBlueColor": "0.49803922 0.73333333 0.70196078",
    "ANSIBrightMagentaColor": "0.83921569 0.60000000 0.71372549",
    "ANSIBrightCyanColor": "0.51372549 0.75294118 0.57254902",
    "ANSIBrightWhiteColor": "1.00000000 0.98431373 0.93725490",
    "BackgroundColor": "0.15294118 0.18039216 0.20000000",
    "TextColor": "0.82745098 0.77647059 0.66666667",
    "TextBoldColor": "0.82745098 0.77647059 0.66666667",
    "CursorColor": "0.82745098 0.77647059 0.66666667",
    "SelectionColor": "0.25490196 0.29411765 0.31372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Everforest Dark Hard"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Everforest Dark Hard.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
