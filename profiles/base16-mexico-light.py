#!/usr/bin/python3
# Mexico Light for macOS Terminal
# License: MIT
# Scheme author: Sheldon Johnson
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
    "ANSIBlackColor": "0.90980392 0.90980392 0.90980392",
    "ANSIRedColor": "0.67058824 0.27450980 0.25882353",
    "ANSIGreenColor": "0.32549020 0.53725490 0.27843137",
    "ANSIYellowColor": "0.96862745 0.60392157 0.05490196",
    "ANSIBlueColor": "0.48627451 0.68627451 0.76078431",
    "ANSIMagentaColor": "0.58823529 0.37647059 0.61960784",
    "ANSICyanColor": "0.29411765 0.50196078 0.57647059",
    "ANSIWhiteColor": "0.15686275 0.15686275 0.15686275",
    "ANSIBrightBlackColor": "0.72156863 0.72156863 0.72156863",
    "ANSIBrightRedColor": "0.67058824 0.27450980 0.25882353",
    "ANSIBrightGreenColor": "0.32549020 0.53725490 0.27843137",
    "ANSIBrightYellowColor": "0.96862745 0.60392157 0.05490196",
    "ANSIBrightBlueColor": "0.48627451 0.68627451 0.76078431",
    "ANSIBrightMagentaColor": "0.58823529 0.37647059 0.61960784",
    "ANSIBrightCyanColor": "0.29411765 0.50196078 0.57647059",
    "ANSIBrightWhiteColor": "0.09411765 0.09411765 0.09411765",
    "BackgroundColor": "0.97254902 0.97254902 0.97254902",
    "TextColor": "0.21960784 0.21960784 0.21960784",
    "TextBoldColor": "0.21960784 0.21960784 0.21960784",
    "CursorColor": "0.21960784 0.21960784 0.21960784",
    "SelectionColor": "0.84705882 0.84705882 0.84705882"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mexico Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mexico Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
