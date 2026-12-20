#!/usr/bin/python3
# Cyberpunk for macOS Terminal
# License: MIT
# Scheme author: benjujo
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
    "ANSIBlackColor": "0.16862745 0.16862745 0.16862745",
    "ANSIRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.38039216 0.80784314 0.23529412",
    "ANSIYellowColor": "1.00000000 1.00000000 0.00000000",
    "ANSIBlueColor": "0.29803922 0.51372549 1.00000000",
    "ANSIMagentaColor": "1.00000000 0.07843137 0.57647059",
    "ANSICyanColor": "0.57647059 0.87843137 0.89019608",
    "ANSIWhiteColor": "0.97254902 0.97254902 0.97254902",
    "ANSIBrightBlackColor": "0.30980392 0.30980392 0.30980392",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.38039216 0.80784314 0.23529412",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.00000000",
    "ANSIBrightBlueColor": "0.29803922 0.51372549 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.07843137 0.57647059",
    "ANSIBrightCyanColor": "0.57647059 0.87843137 0.89019608",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.86274510 0.86274510 0.80000000",
    "TextBoldColor": "0.86274510 0.86274510 0.80000000",
    "CursorColor": "0.86274510 0.86274510 0.80000000",
    "SelectionColor": "0.21960784 0.21960784 0.21960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cyberpunk"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cyberpunk.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
