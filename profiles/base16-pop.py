#!/usr/bin/python3
# Pop for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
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
    "ANSIRedColor": "0.92156863 0.00000000 0.54117647",
    "ANSIGreenColor": "0.21568627 0.70196078 0.28627451",
    "ANSIYellowColor": "0.97254902 0.79215686 0.07058824",
    "ANSIBlueColor": "0.05490196 0.35294118 0.58039216",
    "ANSIMagentaColor": "0.70196078 0.11764706 0.55294118",
    "ANSICyanColor": "0.00000000 0.66666667 0.73333333",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.31372549 0.31372549 0.31372549",
    "ANSIBrightRedColor": "0.92156863 0.00000000 0.54117647",
    "ANSIBrightGreenColor": "0.21568627 0.70196078 0.28627451",
    "ANSIBrightYellowColor": "0.97254902 0.79215686 0.07058824",
    "ANSIBrightBlueColor": "0.05490196 0.35294118 0.58039216",
    "ANSIBrightMagentaColor": "0.70196078 0.11764706 0.55294118",
    "ANSIBrightCyanColor": "0.00000000 0.66666667 0.73333333",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.18823529 0.18823529 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pop"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pop.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
