#!/usr/bin/python3
# Summerfruit Dark for macOS Terminal
# License: MIT
# Scheme author: Christopher Corley (http://christop.club/)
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.12549020",
    "ANSIRedColor": "1.00000000 0.00000000 0.52549020",
    "ANSIGreenColor": "0.00000000 0.78823529 0.09411765",
    "ANSIYellowColor": "0.67058824 0.65882353 0.00000000",
    "ANSIBlueColor": "0.21568627 0.46666667 0.90196078",
    "ANSIMagentaColor": "0.67843137 0.00000000 0.63137255",
    "ANSICyanColor": "0.12156863 0.66666667 0.66666667",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.31372549 0.31372549 0.31372549",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.52549020",
    "ANSIBrightGreenColor": "0.00000000 0.78823529 0.09411765",
    "ANSIBrightYellowColor": "0.67058824 0.65882353 0.00000000",
    "ANSIBrightBlueColor": "0.21568627 0.46666667 0.90196078",
    "ANSIBrightMagentaColor": "0.67843137 0.00000000 0.63137255",
    "ANSIBrightCyanColor": "0.12156863 0.66666667 0.66666667",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.08235294 0.08235294 0.08235294",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.18823529 0.18823529 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Summerfruit Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Summerfruit Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
