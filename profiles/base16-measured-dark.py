#!/usr/bin/python3
# Measured Dark for macOS Terminal
# License: MIT
# Scheme author: Measured (https://measured.co)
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
    "ANSIBlackColor": "0.00000000 0.22745098 0.21960784",
    "ANSIRedColor": "0.80784314 0.49411765 0.55686275",
    "ANSIGreenColor": "0.33725490 0.75686275 0.43529412",
    "ANSIYellowColor": "0.74901961 0.67450980 0.30588235",
    "ANSIBlueColor": "0.53333333 0.69019608 0.85490196",
    "ANSIMagentaColor": "0.70196078 0.60784314 0.87843137",
    "ANSICyanColor": "0.38431373 0.75294118 0.74509804",
    "ANSIWhiteColor": "0.93725490 0.93725490 0.93725490",
    "ANSIBrightBlackColor": "0.67058824 0.67058824 0.67058824",
    "ANSIBrightRedColor": "0.80784314 0.49411765 0.55686275",
    "ANSIBrightGreenColor": "0.33725490 0.75686275 0.43529412",
    "ANSIBrightYellowColor": "0.74901961 0.67450980 0.30588235",
    "ANSIBrightBlueColor": "0.53333333 0.69019608 0.85490196",
    "ANSIBrightMagentaColor": "0.70196078 0.60784314 0.87843137",
    "ANSIBrightCyanColor": "0.38431373 0.75294118 0.74509804",
    "ANSIBrightWhiteColor": "0.96078431 0.96078431 0.96078431",
    "BackgroundColor": "0.00000000 0.12941176 0.12156863",
    "TextColor": "0.86274510 0.86274510 0.86274510",
    "TextBoldColor": "0.86274510 0.86274510 0.86274510",
    "CursorColor": "0.86274510 0.86274510 0.86274510",
    "SelectionColor": "0.00000000 0.32941176 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Measured Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Measured Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
