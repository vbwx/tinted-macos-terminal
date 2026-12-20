#!/usr/bin/python3
# Material Vivid for macOS Terminal
# License: MIT
# Scheme author: joshyrobot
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
    "ANSIBlackColor": "0.15294118 0.16078431 0.17254902",
    "ANSIRedColor": "0.95686275 0.26274510 0.21176471",
    "ANSIGreenColor": "0.00000000 0.90196078 0.46274510",
    "ANSIYellowColor": "1.00000000 0.92156863 0.23137255",
    "ANSIBlueColor": "0.12941176 0.58823529 0.95294118",
    "ANSIMagentaColor": "0.40392157 0.22745098 0.71764706",
    "ANSICyanColor": "0.00000000 0.73725490 0.83137255",
    "ANSIWhiteColor": "0.61960784 0.61960784 0.61960784",
    "ANSIBrightBlackColor": "0.26666667 0.27450980 0.30196078",
    "ANSIBrightRedColor": "0.95686275 0.26274510 0.21176471",
    "ANSIBrightGreenColor": "0.00000000 0.90196078 0.46274510",
    "ANSIBrightYellowColor": "1.00000000 0.92156863 0.23137255",
    "ANSIBrightBlueColor": "0.12941176 0.58823529 0.95294118",
    "ANSIBrightMagentaColor": "0.40392157 0.22745098 0.71764706",
    "ANSIBrightCyanColor": "0.00000000 0.73725490 0.83137255",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.12549020 0.12941176 0.14117647",
    "TextColor": "0.50196078 0.52549020 0.54509804",
    "TextBoldColor": "0.50196078 0.52549020 0.54509804",
    "CursorColor": "0.50196078 0.52549020 0.54509804",
    "SelectionColor": "0.19607843 0.21176471 0.22352941"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Material Vivid"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Material Vivid.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
