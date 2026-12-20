#!/usr/bin/python3
# Cupertino for macOS Terminal
# License: MIT
# Scheme author: Defman21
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
    "ANSIBlackColor": "0.75294118 0.75294118 0.75294118",
    "ANSIRedColor": "0.76862745 0.10196078 0.08235294",
    "ANSIGreenColor": "0.00000000 0.45490196 0.00000000",
    "ANSIYellowColor": "0.50980392 0.41960784 0.15686275",
    "ANSIBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIMagentaColor": "0.66274510 0.05098039 0.56862745",
    "ANSICyanColor": "0.19215686 0.51764706 0.58431373",
    "ANSIWhiteColor": "0.25098039 0.25098039 0.25098039",
    "ANSIBrightBlackColor": "0.50196078 0.50196078 0.50196078",
    "ANSIBrightRedColor": "0.76862745 0.10196078 0.08235294",
    "ANSIBrightGreenColor": "0.00000000 0.45490196 0.00000000",
    "ANSIBrightYellowColor": "0.50980392 0.41960784 0.15686275",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBrightMagentaColor": "0.66274510 0.05098039 0.56862745",
    "ANSIBrightCyanColor": "0.19215686 0.51764706 0.58431373",
    "ANSIBrightWhiteColor": "0.36862745 0.36862745 0.36862745",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.25098039 0.25098039 0.25098039",
    "TextBoldColor": "0.25098039 0.25098039 0.25098039",
    "CursorColor": "0.25098039 0.25098039 0.25098039",
    "SelectionColor": "0.75294118 0.75294118 0.75294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cupertino"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cupertino.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
