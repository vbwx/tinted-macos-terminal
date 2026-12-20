#!/usr/bin/python3
# Nebula for macOS Terminal
# License: MIT
# Scheme author: Gabriel Fontes (https://github.com/Misterio77)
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
    "ANSIBlackColor": "0.25490196 0.30980392 0.37647059",
    "ANSIRedColor": "0.46666667 0.47843137 0.73725490",
    "ANSIGreenColor": "0.39607843 0.38431373 0.65882353",
    "ANSIYellowColor": "0.30980392 0.56470588 0.38431373",
    "ANSIBlueColor": "0.30196078 0.41960784 0.71372549",
    "ANSIMagentaColor": "0.44313725 0.42352941 0.68235294",
    "ANSICyanColor": "0.13333333 0.43529412 0.40784314",
    "ANSIWhiteColor": "0.78039216 0.78823529 0.80392157",
    "ANSIBrightBlackColor": "0.43137255 0.43529412 0.44705882",
    "ANSIBrightRedColor": "0.46666667 0.47843137 0.73725490",
    "ANSIBrightGreenColor": "0.39607843 0.38431373 0.65882353",
    "ANSIBrightYellowColor": "0.30980392 0.56470588 0.38431373",
    "ANSIBrightBlueColor": "0.30196078 0.41960784 0.71372549",
    "ANSIBrightMagentaColor": "0.44313725 0.42352941 0.68235294",
    "ANSIBrightCyanColor": "0.13333333 0.43529412 0.40784314",
    "ANSIBrightWhiteColor": "0.55294118 0.74117647 0.66666667",
    "BackgroundColor": "0.13333333 0.15294118 0.23137255",
    "TextColor": "0.64313725 0.65098039 0.66274510",
    "TextBoldColor": "0.64313725 0.65098039 0.66274510",
    "CursorColor": "0.64313725 0.65098039 0.66274510",
    "SelectionColor": "0.35294118 0.51372549 0.50196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nebula"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nebula.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
