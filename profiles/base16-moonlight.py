#!/usr/bin/python3
# Moonlight for macOS Terminal
# License: MIT
# Scheme author: Jeremy Swinarton (https://github.com/jswinarton)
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
    "ANSIBlackColor": "0.25098039 0.23529412 0.39215686",
    "ANSIRedColor": "1.00000000 0.32549020 0.43921569",
    "ANSIGreenColor": "0.17647059 0.95686275 0.75294118",
    "ANSIYellowColor": "1.00000000 0.78039216 0.46666667",
    "ANSIBlueColor": "0.25098039 1.00000000 1.00000000",
    "ANSIMagentaColor": "0.72549020 0.58039216 0.94509804",
    "ANSICyanColor": "0.01568627 0.81960784 0.97647059",
    "ANSIWhiteColor": "0.70588235 0.64313725 0.95686275",
    "ANSIBrightBlackColor": "0.45490196 0.54901961 0.83921569",
    "ANSIBrightRedColor": "1.00000000 0.32549020 0.43921569",
    "ANSIBrightGreenColor": "0.17647059 0.95686275 0.75294118",
    "ANSIBrightYellowColor": "1.00000000 0.78039216 0.46666667",
    "ANSIBrightBlueColor": "0.25098039 1.00000000 1.00000000",
    "ANSIBrightMagentaColor": "0.72549020 0.58039216 0.94509804",
    "ANSIBrightCyanColor": "0.01568627 0.81960784 0.97647059",
    "ANSIBrightWhiteColor": "0.93725490 0.26274510 0.98039216",
    "BackgroundColor": "0.12941176 0.13725490 0.21568627",
    "TextColor": "0.63921569 0.67450980 0.88235294",
    "TextBoldColor": "0.63921569 0.67450980 0.88235294",
    "CursorColor": "0.63921569 0.67450980 0.88235294",
    "SelectionColor": "0.34901961 0.38823529 0.60000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Moonlight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Moonlight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
