#!/usr/bin/python3
# Pastelón de Amarillos for macOS Terminal
# License: MIT
# Scheme author: Richard Martinez (https://sonofmartinus.com)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.94901961 0.81568627 0.51372549",
    "ANSIRedColor": "0.65098039 0.23921569 0.29019608",
    "ANSIGreenColor": "0.19607843 0.43921569 0.33725490",
    "ANSIYellowColor": "0.51764706 0.40000000 0.00000000",
    "ANSIBlueColor": "0.21176471 0.37254902 0.56862745",
    "ANSIMagentaColor": "0.47058824 0.29019608 0.47058824",
    "ANSICyanColor": "0.15294118 0.43137255 0.42352941",
    "ANSIWhiteColor": "0.18431373 0.10980392 0.18039216",
    "ANSIBrightBlackColor": "0.50196078 0.38039216 0.41960784",
    "ANSIBrightRedColor": "0.65882353 0.43137255 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.48235294 0.47058824",
    "ANSIBrightYellowColor": "0.00000000 0.48235294 0.30588235",
    "ANSIBrightBlueColor": "0.60784314 0.20000000 0.58431373",
    "ANSIBrightMagentaColor": "0.52941176 0.18823529 0.12156863",
    "ANSIBrightCyanColor": "0.00000000 0.36862745 0.72156863",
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
