#!/usr/bin/python3
# Papel for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.55686275 0.52156863 0.46274510",
    "ANSIRedColor": "0.75294118 0.22352941 0.16862745",
    "ANSIGreenColor": "0.36862745 0.47843137 0.15686275",
    "ANSIYellowColor": "0.65882353 0.46274510 0.10196078",
    "ANSIBlueColor": "0.17254902 0.42352941 0.62745098",
    "ANSIMagentaColor": "0.60784314 0.30196078 0.55686275",
    "ANSICyanColor": "0.16470588 0.54117647 0.47843137",
    "ANSIWhiteColor": "0.58431373 0.54509804 0.48627451",
    "ANSIBrightBlackColor": "0.60392157 0.54901961 0.46274510",
    "ANSIBrightRedColor": "0.75294118 0.22352941 0.16862745",
    "ANSIBrightGreenColor": "0.36862745 0.47843137 0.15686275",
    "ANSIBrightYellowColor": "0.65882353 0.46274510 0.10196078",
    "ANSIBrightBlueColor": "0.17254902 0.42352941 0.62745098",
    "ANSIBrightMagentaColor": "0.60784314 0.30196078 0.55686275",
    "ANSIBrightCyanColor": "0.16470588 0.54117647 0.47843137",
    "ANSIBrightWhiteColor": "0.93725490 0.90980392 0.84705882",
    "BackgroundColor": "0.96078431 0.93725490 0.88627451",
    "TextColor": "0.22745098 0.18039216 0.12549020",
    "TextBoldColor": "0.22745098 0.18039216 0.12549020",
    "CursorColor": "0.22745098 0.18039216 0.12549020",
    "SelectionColor": "0.87843137 0.81568627 0.67450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Papel"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Papel.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
