#!/usr/bin/python3
# PaperColor Dark for macOS Terminal
# License: MIT
# Scheme author: Nguyen Nguyen (https://github.com/NLKNguyen/papercolor-theme)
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
    "ANSIBlackColor": "0.18823529 0.18823529 0.18823529",
    "ANSIRedColor": "0.68627451 0.00000000 0.37254902",
    "ANSIGreenColor": "0.37254902 0.68627451 0.00000000",
    "ANSIYellowColor": "0.84313725 0.68627451 0.37254902",
    "ANSIBlueColor": "0.37254902 0.68627451 0.84313725",
    "ANSIMagentaColor": "0.68627451 0.52941176 0.84313725",
    "ANSICyanColor": "1.00000000 0.68627451 0.00000000",
    "ANSIWhiteColor": "0.73725490 0.73725490 0.73725490",
    "ANSIBrightBlackColor": "0.50196078 0.50196078 0.50196078",
    "ANSIBrightRedColor": "0.84313725 0.00000000 0.37254902",
    "ANSIBrightGreenColor": "1.00000000 0.84313725 0.37254902",
    "ANSIBrightYellowColor": "0.52941176 0.84313725 0.37254902",
    "ANSIBrightBlueColor": "1.00000000 0.84313725 0.00000000",
    "ANSIBrightMagentaColor": "0.52941176 0.84313725 1.00000000",
    "ANSIBrightCyanColor": "0.52941176 0.84313725 0.00000000",
    "ANSIBrightWhiteColor": "0.77647059 0.77647059 0.77647059",
    "BackgroundColor": "0.10980392 0.10980392 0.10980392",
    "TextColor": "0.81568627 0.81568627 0.81568627",
    "TextBoldColor": "0.81568627 0.81568627 0.81568627",
    "CursorColor": "0.81568627 0.81568627 0.81568627",
    "SelectionColor": "0.22745098 0.22745098 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "PaperColor Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "PaperColor Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
