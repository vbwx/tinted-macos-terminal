#!/usr/bin/python3
# Outrun Dark for macOS Terminal
# License: MIT
# Scheme author: Hugo Delahousse (http://github.com/hugodelahousse/)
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.29019608",
    "ANSIRedColor": "1.00000000 0.25882353 0.25882353",
    "ANSIGreenColor": "0.34901961 0.94509804 0.46274510",
    "ANSIYellowColor": "0.95294118 0.90980392 0.46666667",
    "ANSIBlueColor": "0.40000000 0.69019608 1.00000000",
    "ANSIMagentaColor": "0.94509804 0.01960784 0.58823529",
    "ANSICyanColor": "0.05490196 0.94117647 0.94117647",
    "ANSIWhiteColor": "0.87843137 0.87843137 1.00000000",
    "ANSIBrightBlackColor": "0.31372549 0.31372549 0.47843137",
    "ANSIBrightRedColor": "1.00000000 0.25882353 0.25882353",
    "ANSIBrightGreenColor": "0.34901961 0.94509804 0.46274510",
    "ANSIBrightYellowColor": "0.95294118 0.90980392 0.46666667",
    "ANSIBrightBlueColor": "0.40000000 0.69019608 1.00000000",
    "ANSIBrightMagentaColor": "0.94509804 0.01960784 0.58823529",
    "ANSIBrightCyanColor": "0.05490196 0.94117647 0.94117647",
    "ANSIBrightWhiteColor": "0.96078431 0.96078431 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.16470588",
    "TextColor": "0.81568627 0.81568627 0.98039216",
    "TextBoldColor": "0.81568627 0.81568627 0.98039216",
    "CursorColor": "0.81568627 0.81568627 0.98039216",
    "SelectionColor": "0.18823529 0.18823529 0.35294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Outrun Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Outrun Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
