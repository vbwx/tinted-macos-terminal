#!/usr/bin/python3
# PaperColor Light for macOS Terminal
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
    "ANSIBlackColor": "0.76862745 0.76862745 0.76862745",
    "ANSIRedColor": "0.84313725 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.52941176 0.00000000",
    "ANSIYellowColor": "0.84313725 0.37254902 0.00000000",
    "ANSIBlueColor": "0.00000000 0.37254902 0.52941176",
    "ANSIMagentaColor": "0.52941176 0.00000000 0.68627451",
    "ANSICyanColor": "0.00000000 0.52941176 0.68627451",
    "ANSIWhiteColor": "0.32156863 0.32156863 0.32156863",
    "ANSIBrightBlackColor": "0.52156863 0.52156863 0.52156863",
    "ANSIBrightRedColor": "0.84313725 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.52941176 0.00000000",
    "ANSIBrightYellowColor": "0.84313725 0.37254902 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.37254902 0.52941176",
    "ANSIBrightMagentaColor": "0.52941176 0.00000000 0.68627451",
    "ANSIBrightCyanColor": "0.00000000 0.52941176 0.68627451",
    "ANSIBrightWhiteColor": "0.26666667 0.26666667 0.26666667",
    "BackgroundColor": "0.93333333 0.93333333 0.93333333",
    "TextColor": "0.36862745 0.36862745 0.36862745",
    "TextBoldColor": "0.36862745 0.36862745 0.36862745",
    "CursorColor": "0.36862745 0.36862745 0.36862745",
    "SelectionColor": "0.61960784 0.61960784 0.61960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "PaperColor Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "PaperColor Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
