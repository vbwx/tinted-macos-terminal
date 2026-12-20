#!/usr/bin/python3
# Blue Forest for macOS Terminal
# License: MIT
# Scheme author: alonsodomin (https://github.com/alonsodomin)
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
    "ANSIBlackColor": "0.11764706 0.36078431 0.11764706",
    "ANSIRedColor": "1.00000000 0.98039216 0.69411765",
    "ANSIGreenColor": "0.50196078 1.00000000 0.50196078",
    "ANSIYellowColor": "0.56862745 0.80000000 1.00000000",
    "ANSIBlueColor": "0.63529412 0.81176471 0.96078431",
    "ANSIMagentaColor": "0.00000000 0.60000000 1.00000000",
    "ANSICyanColor": "0.50196078 1.00000000 0.50196078",
    "ANSIWhiteColor": "0.56862745 0.80000000 1.00000000",
    "ANSIBrightBlackColor": "0.62745098 1.00000000 0.62745098",
    "ANSIBrightRedColor": "1.00000000 0.98039216 0.69411765",
    "ANSIBrightGreenColor": "0.50196078 1.00000000 0.50196078",
    "ANSIBrightYellowColor": "0.56862745 0.80000000 1.00000000",
    "ANSIBrightBlueColor": "0.63529412 0.81176471 0.96078431",
    "ANSIBrightMagentaColor": "0.00000000 0.60000000 1.00000000",
    "ANSIBrightCyanColor": "0.50196078 1.00000000 0.50196078",
    "ANSIBrightWhiteColor": "0.21568627 0.34117647 0.50196078",
    "BackgroundColor": "0.07843137 0.12156863 0.18039216",
    "TextColor": "1.00000000 0.80000000 0.20000000",
    "TextBoldColor": "1.00000000 0.80000000 0.20000000",
    "CursorColor": "1.00000000 0.80000000 0.20000000",
    "SelectionColor": "0.15294118 0.24313725 0.36078431"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Blue Forest"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Blue Forest.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
