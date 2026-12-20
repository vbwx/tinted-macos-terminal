#!/usr/bin/python3
# Tango Adapted for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.94509804 0.94509804 0.94509804",
    "ANSIRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.34901961 0.83529412 0.00000000",
    "ANSIYellowColor": "0.93725490 0.79215686 0.00000000",
    "ANSIBlueColor": "0.00000000 0.63137255 1.00000000",
    "ANSIMagentaColor": "0.75686275 0.49411765 0.79607843",
    "ANSICyanColor": "0.00000000 0.81568627 0.83921569",
    "ANSIWhiteColor": "0.19607843 0.19607843 0.19607843",
    "ANSIBrightBlackColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.07058824",
    "ANSIBrightGreenColor": "0.57647059 0.99607843 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 0.94117647 0.12941176",
    "ANSIBrightBlueColor": "0.53333333 0.78823529 1.00000000",
    "ANSIBrightMagentaColor": "0.90980392 0.65098039 0.88235294",
    "ANSIBrightCyanColor": "0.00000000 0.99215686 1.00000000",
    "ANSIBrightWhiteColor": "0.00000000 0.00000000 0.00000000",
    "BackgroundColor": "0.99607843 1.00000000 1.00000000",
    "TextColor": "0.30980392 0.30980392 0.30980392",
    "TextBoldColor": "0.30980392 0.30980392 0.30980392",
    "CursorColor": "0.30980392 0.30980392 0.30980392",
    "SelectionColor": "0.86274510 0.86274510 0.86274510"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tango Adapted"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tango Adapted.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
