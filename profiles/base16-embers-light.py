#!/usr/bin/python3
# Embers Light for macOS Terminal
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
    "ANSIBlackColor": "0.74509804 0.71372549 0.68235294",
    "ANSIRedColor": "0.50980392 0.42745098 0.34117647",
    "ANSIGreenColor": "0.34117647 0.50980392 0.42745098",
    "ANSIYellowColor": "0.42745098 0.50980392 0.34117647",
    "ANSIBlueColor": "0.42745098 0.34117647 0.50980392",
    "ANSIMagentaColor": "0.50980392 0.34117647 0.42745098",
    "ANSICyanColor": "0.34117647 0.42745098 0.50980392",
    "ANSIWhiteColor": "0.17254902 0.14901961 0.12549020",
    "ANSIBrightBlackColor": "0.54117647 0.50196078 0.45882353",
    "ANSIBrightRedColor": "0.50980392 0.42745098 0.34117647",
    "ANSIBrightGreenColor": "0.34117647 0.50980392 0.42745098",
    "ANSIBrightYellowColor": "0.42745098 0.50980392 0.34117647",
    "ANSIBrightBlueColor": "0.42745098 0.34117647 0.50980392",
    "ANSIBrightMagentaColor": "0.50980392 0.34117647 0.42745098",
    "ANSIBrightCyanColor": "0.34117647 0.42745098 0.50980392",
    "ANSIBrightWhiteColor": "0.08627451 0.07450980 0.05882353",
    "BackgroundColor": "0.85882353 0.83921569 0.81960784",
    "TextColor": "0.26274510 0.23137255 0.19607843",
    "TextBoldColor": "0.26274510 0.23137255 0.19607843",
    "CursorColor": "0.26274510 0.23137255 0.19607843",
    "SelectionColor": "0.63921569 0.60392157 0.56470588"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Embers Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Embers Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
