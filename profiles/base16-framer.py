#!/usr/bin/python3
# Framer for macOS Terminal
# License: MIT
# Scheme author: Framer (Maintained by Jesse Hoyos)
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
    "ANSIBlackColor": "0.08235294 0.08235294 0.08235294",
    "ANSIRedColor": "0.99215686 0.53333333 0.41960784",
    "ANSIGreenColor": "0.19607843 0.80000000 0.86274510",
    "ANSIYellowColor": "0.99607843 0.79607843 0.43137255",
    "ANSIBlueColor": "0.12549020 0.73725490 0.98823529",
    "ANSIMagentaColor": "0.72941176 0.54901961 0.98823529",
    "ANSICyanColor": "0.67450980 0.86666667 0.99215686",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.45490196 0.45490196 0.45490196",
    "ANSIBrightRedColor": "0.99215686 0.53333333 0.41960784",
    "ANSIBrightGreenColor": "0.19607843 0.80000000 0.86274510",
    "ANSIBrightYellowColor": "0.99607843 0.79607843 0.43137255",
    "ANSIBrightBlueColor": "0.12549020 0.73725490 0.98823529",
    "ANSIBrightMagentaColor": "0.72941176 0.54901961 0.98823529",
    "ANSIBrightCyanColor": "0.67450980 0.86666667 0.99215686",
    "ANSIBrightWhiteColor": "0.93333333 0.93333333 0.93333333",
    "BackgroundColor": "0.09411765 0.09411765 0.09411765",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.27450980 0.27450980 0.27450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Framer"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Framer.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
