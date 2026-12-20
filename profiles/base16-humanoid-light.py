#!/usr/bin/python3
# Humanoid light for macOS Terminal
# License: MIT
# Scheme author: Thomas (tasmo) Friese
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
    "ANSIBlackColor": "0.93725490 0.93725490 0.91372549",
    "ANSIRedColor": "0.69019608 0.08235294 0.10196078",
    "ANSIGreenColor": "0.21960784 0.55686275 0.23529412",
    "ANSIYellowColor": "1.00000000 0.71372549 0.15294118",
    "ANSIBlueColor": "0.00000000 0.50980392 0.78823529",
    "ANSIMagentaColor": "0.43921569 0.05882353 0.59607843",
    "ANSICyanColor": "0.00000000 0.55686275 0.55686275",
    "ANSIWhiteColor": "0.18431373 0.20000000 0.21568627",
    "ANSIBrightBlackColor": "0.75294118 0.75294118 0.74117647",
    "ANSIBrightRedColor": "0.69019608 0.08235294 0.10196078",
    "ANSIBrightGreenColor": "0.21960784 0.55686275 0.23529412",
    "ANSIBrightYellowColor": "1.00000000 0.71372549 0.15294118",
    "ANSIBrightBlueColor": "0.00000000 0.50980392 0.78823529",
    "ANSIBrightMagentaColor": "0.43921569 0.05882353 0.59607843",
    "ANSIBrightCyanColor": "0.00000000 0.55686275 0.55686275",
    "ANSIBrightWhiteColor": "0.02745098 0.02745098 0.03137255",
    "BackgroundColor": "0.97254902 0.97254902 0.94901961",
    "TextColor": "0.13725490 0.14901961 0.16078431",
    "TextBoldColor": "0.13725490 0.14901961 0.16078431",
    "CursorColor": "0.13725490 0.14901961 0.16078431",
    "SelectionColor": "0.87058824 0.87058824 0.84705882"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Humanoid light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Humanoid light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
