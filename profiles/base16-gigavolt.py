#!/usr/bin/python3
# Gigavolt for macOS Terminal
# License: MIT
# Scheme author: Aidan Swope (http://github.com/Whillikers)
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
    "ANSIBlackColor": "0.17647059 0.18823529 0.23921569",
    "ANSIRedColor": "1.00000000 0.40000000 0.10196078",
    "ANSIGreenColor": "0.94901961 0.90196078 0.66274510",
    "ANSIYellowColor": "1.00000000 0.86274510 0.17647059",
    "ANSIBlueColor": "0.25098039 0.74901961 1.00000000",
    "ANSIMagentaColor": "0.68235294 0.58039216 0.97647059",
    "ANSICyanColor": "0.98431373 0.41568627 0.79607843",
    "ANSIWhiteColor": "0.93725490 0.94117647 0.97647059",
    "ANSIBrightBlackColor": "0.63137255 0.82352941 0.90196078",
    "ANSIBrightRedColor": "1.00000000 0.40000000 0.10196078",
    "ANSIBrightGreenColor": "0.94901961 0.90196078 0.66274510",
    "ANSIBrightYellowColor": "1.00000000 0.86274510 0.17647059",
    "ANSIBrightBlueColor": "0.25098039 0.74901961 1.00000000",
    "ANSIBrightMagentaColor": "0.68235294 0.58039216 0.97647059",
    "ANSIBrightCyanColor": "0.98431373 0.41568627 0.79607843",
    "ANSIBrightWhiteColor": "0.94901961 0.98431373 1.00000000",
    "BackgroundColor": "0.12549020 0.12941176 0.14901961",
    "TextColor": "0.91372549 0.90588235 0.88235294",
    "TextBoldColor": "0.91372549 0.90588235 0.88235294",
    "CursorColor": "0.91372549 0.90588235 0.88235294",
    "SelectionColor": "0.35294118 0.34117647 0.43137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gigavolt"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gigavolt.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
