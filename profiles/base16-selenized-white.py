#!/usr/bin/python3
# selenized-white for macOS Terminal
# License: MIT
# Scheme author: Jan Warchol (https://github.com/jan-warchol/selenized) / adapted to base16 by ali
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
    "ANSIBlackColor": "0.92156863 0.92156863 0.92156863",
    "ANSIRedColor": "0.74901961 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.51764706 0.00000000",
    "ANSIYellowColor": "0.68627451 0.52156863 0.00000000",
    "ANSIBlueColor": "0.00000000 0.32941176 0.81176471",
    "ANSIMagentaColor": "0.41960784 0.25098039 0.76470588",
    "ANSICyanColor": "0.00000000 0.60392157 0.54117647",
    "ANSIWhiteColor": "0.15686275 0.15686275 0.15686275",
    "ANSIBrightBlackColor": "0.52941176 0.52941176 0.52941176",
    "ANSIBrightRedColor": "0.74901961 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.51764706 0.00000000",
    "ANSIBrightYellowColor": "0.68627451 0.52156863 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.32941176 0.81176471",
    "ANSIBrightMagentaColor": "0.41960784 0.25098039 0.76470588",
    "ANSIBrightCyanColor": "0.00000000 0.60392157 0.54117647",
    "ANSIBrightWhiteColor": "0.15686275 0.15686275 0.15686275",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.27843137 0.27843137 0.27843137",
    "TextBoldColor": "0.27843137 0.27843137 0.27843137",
    "CursorColor": "0.27843137 0.27843137 0.27843137",
    "SelectionColor": "0.80392157 0.80392157 0.80392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "selenized-white"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "selenized-white.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
