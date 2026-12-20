#!/usr/bin/python3
# lime for macOS Terminal
# License: MIT
# Scheme author: limelier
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.18823529",
    "ANSIRedColor": "1.00000000 0.40000000 0.16470588",
    "ANSIGreenColor": "0.54901961 0.85098039 0.48627451",
    "ANSIYellowColor": "1.00000000 0.81960784 0.36862745",
    "ANSIBlueColor": "0.16862745 0.57254902 0.43529412",
    "ANSIMagentaColor": "0.10588235 0.50980392 0.37254902",
    "ANSICyanColor": "0.29803922 0.67843137 0.51372549",
    "ANSIWhiteColor": "1.00000000 0.94901961 0.81960784",
    "ANSIBrightBlackColor": "0.19215686 0.19215686 0.25098039",
    "ANSIBrightRedColor": "1.00000000 0.40000000 0.16470588",
    "ANSIBrightGreenColor": "0.54901961 0.85098039 0.48627451",
    "ANSIBrightYellowColor": "1.00000000 0.81960784 0.36862745",
    "ANSIBrightBlueColor": "0.16862745 0.57254902 0.43529412",
    "ANSIBrightMagentaColor": "0.10588235 0.50980392 0.37254902",
    "ANSIBrightCyanColor": "0.29803922 0.67843137 0.51372549",
    "ANSIBrightWhiteColor": "1.00000000 0.97254902 0.88235294",
    "BackgroundColor": "0.10196078 0.10196078 0.18431373",
    "TextColor": "0.50588235 0.50588235 0.45882353",
    "TextBoldColor": "0.50588235 0.50588235 0.45882353",
    "CursorColor": "0.50588235 0.50588235 0.45882353",
    "SelectionColor": "0.16470588 0.16470588 0.24705882"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "lime"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "lime.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
