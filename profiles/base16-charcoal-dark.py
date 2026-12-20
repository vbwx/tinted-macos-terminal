#!/usr/bin/python3
# Charcoal Dark for macOS Terminal
# License: MIT
# Scheme author: Mubin Muhammad (https://github.com/mubin6th)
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
    "ANSIBlackColor": "0.13725490 0.10588235 0.05490196",
    "ANSIRedColor": "0.65882353 0.54901961 0.38431373",
    "ANSIGreenColor": "0.87058824 0.78431373 0.65490196",
    "ANSIYellowColor": "0.87058824 0.78431373 0.65490196",
    "ANSIBlueColor": "0.76470588 0.66274510 0.51372549",
    "ANSIMagentaColor": "0.65882353 0.54901961 0.38431373",
    "ANSICyanColor": "0.87058824 0.78431373 0.65490196",
    "ANSIWhiteColor": "0.87058824 0.78431373 0.65490196",
    "ANSIBrightBlackColor": "0.34117647 0.27450980 0.17254902",
    "ANSIBrightRedColor": "0.65882353 0.54901961 0.38431373",
    "ANSIBrightGreenColor": "0.87058824 0.78431373 0.65490196",
    "ANSIBrightYellowColor": "0.87058824 0.78431373 0.65490196",
    "ANSIBrightBlueColor": "0.76470588 0.66274510 0.51372549",
    "ANSIBrightMagentaColor": "0.65882353 0.54901961 0.38431373",
    "ANSIBrightCyanColor": "0.87058824 0.78431373 0.65490196",
    "ANSIBrightWhiteColor": "0.13725490 0.10588235 0.05490196",
    "BackgroundColor": "0.05882353 0.04313725 0.01960784",
    "TextColor": "0.76470588 0.66274510 0.51372549",
    "TextBoldColor": "0.76470588 0.66274510 0.51372549",
    "CursorColor": "0.76470588 0.66274510 0.51372549",
    "SelectionColor": "0.16470588 0.12549020 0.07058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Charcoal Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Charcoal Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
