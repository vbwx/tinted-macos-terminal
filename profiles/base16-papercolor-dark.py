#!/usr/bin/python3
# PaperColor Dark for macOS Terminal
# License: MIT
# Scheme author: Jon Leopard (http://github.com/jonleopard), Tinted Theming (https://github.com/tinted-theming), based on PaperColor Theme (https://github.com/NLKNguyen/papercolor-theme)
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
    "ANSIBlackColor": "0.21176471 0.21176471 0.21176471",
    "ANSIRedColor": "1.00000000 0.37254902 0.68627451",
    "ANSIGreenColor": "0.37254902 0.68627451 0.37254902",
    "ANSIYellowColor": "1.00000000 0.68627451 0.00000000",
    "ANSIBlueColor": "0.37254902 0.68627451 0.84313725",
    "ANSIMagentaColor": "0.68627451 0.52941176 0.84313725",
    "ANSICyanColor": "0.00000000 0.68627451 0.68627451",
    "ANSIWhiteColor": "0.72156863 0.72156863 0.72156863",
    "ANSIBrightBlackColor": "0.34509804 0.34509804 0.34509804",
    "ANSIBrightRedColor": "1.00000000 0.37254902 0.68627451",
    "ANSIBrightGreenColor": "0.37254902 0.68627451 0.37254902",
    "ANSIBrightYellowColor": "1.00000000 0.68627451 0.00000000",
    "ANSIBrightBlueColor": "0.37254902 0.68627451 0.84313725",
    "ANSIBrightMagentaColor": "0.68627451 0.52941176 0.84313725",
    "ANSIBrightCyanColor": "0.00000000 0.68627451 0.68627451",
    "ANSIBrightWhiteColor": "0.81568627 0.81568627 0.81568627",
    "BackgroundColor": "0.10980392 0.10980392 0.10980392",
    "TextColor": "0.61960784 0.61960784 0.61960784",
    "TextBoldColor": "0.61960784 0.61960784 0.61960784",
    "CursorColor": "0.61960784 0.61960784 0.61960784",
    "SelectionColor": "0.25882353 0.25882353 0.25882353"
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
