#!/usr/bin/python3
# Harmonic16 Light for macOS Terminal
# License: MIT
# Scheme author: Jannik Siebert (https://github.com/janniks)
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
    "ANSIBlackColor": "0.89803922 0.92156863 0.94509804",
    "ANSIRedColor": "0.74901961 0.54509804 0.33725490",
    "ANSIGreenColor": "0.33725490 0.74901961 0.54509804",
    "ANSIYellowColor": "0.54509804 0.74901961 0.33725490",
    "ANSIBlueColor": "0.54509804 0.33725490 0.74901961",
    "ANSIMagentaColor": "0.74901961 0.33725490 0.54509804",
    "ANSICyanColor": "0.33725490 0.54509804 0.74901961",
    "ANSIWhiteColor": "0.13333333 0.23137255 0.32941176",
    "ANSIBrightBlackColor": "0.66666667 0.73725490 0.80784314",
    "ANSIBrightRedColor": "0.74901961 0.54509804 0.33725490",
    "ANSIBrightGreenColor": "0.33725490 0.74901961 0.54509804",
    "ANSIBrightYellowColor": "0.54509804 0.74901961 0.33725490",
    "ANSIBrightBlueColor": "0.54509804 0.33725490 0.74901961",
    "ANSIBrightMagentaColor": "0.74901961 0.33725490 0.54509804",
    "ANSIBrightCyanColor": "0.33725490 0.54509804 0.74901961",
    "ANSIBrightWhiteColor": "0.04313725 0.10980392 0.17254902",
    "BackgroundColor": "0.96862745 0.97647059 0.98431373",
    "TextColor": "0.25098039 0.36078431 0.47450980",
    "TextBoldColor": "0.25098039 0.36078431 0.47450980",
    "CursorColor": "0.25098039 0.36078431 0.47450980",
    "SelectionColor": "0.79607843 0.83921569 0.88627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Harmonic16 Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Harmonic16 Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
