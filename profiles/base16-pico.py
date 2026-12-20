#!/usr/bin/python3
# Pico for macOS Terminal
# License: MIT
# Scheme author: PICO-8 (http://www.lexaloffle.com/pico-8.php)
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
    "ANSIBlackColor": "0.11372549 0.16862745 0.32549020",
    "ANSIRedColor": "1.00000000 0.00000000 0.30196078",
    "ANSIGreenColor": "0.00000000 0.90588235 0.33725490",
    "ANSIYellowColor": "1.00000000 0.94117647 0.14117647",
    "ANSIBlueColor": "0.51372549 0.46274510 0.61176471",
    "ANSIMagentaColor": "1.00000000 0.46666667 0.65882353",
    "ANSICyanColor": "0.16078431 0.67843137 1.00000000",
    "ANSIWhiteColor": "0.76078431 0.76470588 0.78039216",
    "ANSIBrightBlackColor": "0.00000000 0.52941176 0.31764706",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.30196078",
    "ANSIBrightGreenColor": "0.00000000 0.90588235 0.33725490",
    "ANSIBrightYellowColor": "1.00000000 0.94117647 0.14117647",
    "ANSIBrightBlueColor": "0.51372549 0.46274510 0.61176471",
    "ANSIBrightMagentaColor": "1.00000000 0.46666667 0.65882353",
    "ANSIBrightCyanColor": "0.16078431 0.67843137 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 0.94509804 0.90980392",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.37254902 0.34117647 0.30980392",
    "TextBoldColor": "0.37254902 0.34117647 0.30980392",
    "CursorColor": "0.37254902 0.34117647 0.30980392",
    "SelectionColor": "0.49411765 0.14509804 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pico"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pico.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
