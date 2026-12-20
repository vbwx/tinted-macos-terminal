#!/usr/bin/python3
# Pastelón de Amarillos for macOS Terminal
# License: MIT
# Scheme author: Richard Martinez (https://sonofmartinus.com)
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
    "ANSIBlackColor": "0.94901961 0.81568627 0.51372549",
    "ANSIRedColor": "0.74117647 0.20784314 0.28235294",
    "ANSIGreenColor": "0.08627451 0.45490196 0.31764706",
    "ANSIYellowColor": "0.58039216 0.39215686 0.00000000",
    "ANSIBlueColor": "0.11764706 0.36470588 0.65882353",
    "ANSIMagentaColor": "0.55294118 0.24705882 0.53725490",
    "ANSICyanColor": "0.00000000 0.44705882 0.43921569",
    "ANSIWhiteColor": "0.18431373 0.10980392 0.18039216",
    "ANSIBrightBlackColor": "0.50196078 0.38039216 0.41960784",
    "ANSIBrightRedColor": "0.74117647 0.20784314 0.28235294",
    "ANSIBrightGreenColor": "0.08627451 0.45490196 0.31764706",
    "ANSIBrightYellowColor": "0.58039216 0.39215686 0.00000000",
    "ANSIBrightBlueColor": "0.11764706 0.36470588 0.65882353",
    "ANSIBrightMagentaColor": "0.55294118 0.24705882 0.53725490",
    "ANSIBrightCyanColor": "0.00000000 0.44705882 0.43921569",
    "ANSIBrightWhiteColor": "0.10980392 0.05882353 0.12549020",
    "BackgroundColor": "1.00000000 0.95686275 0.83921569",
    "TextColor": "0.26274510 0.17254902 0.23137255",
    "TextBoldColor": "0.26274510 0.17254902 0.23137255",
    "CursorColor": "0.26274510 0.17254902 0.23137255",
    "SelectionColor": "0.83921569 0.60784314 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pastelón de Amarillos"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pastelón de Amarillos.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
