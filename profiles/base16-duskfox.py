#!/usr/bin/python3
# duskfox for macOS Terminal
# License: MIT
# Scheme author: EdenEast (https://github.com/EdenEast)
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
    "ANSIBlackColor": "0.17647059 0.16470588 0.27058824",
    "ANSIRedColor": "0.92156863 0.43529412 0.57254902",
    "ANSIGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIYellowColor": "0.96470588 0.75686275 0.46666667",
    "ANSIBlueColor": "0.33725490 0.62352941 0.72941176",
    "ANSIMagentaColor": "0.76862745 0.65490196 0.90588235",
    "ANSICyanColor": "0.61176471 0.81176471 0.84705882",
    "ANSIWhiteColor": "0.80392157 0.79607843 0.87843137",
    "ANSIBrightBlackColor": "0.27843137 0.25098039 0.49019608",
    "ANSIBrightRedColor": "0.92156863 0.43529412 0.57254902",
    "ANSIBrightGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIBrightYellowColor": "0.96470588 0.75686275 0.46666667",
    "ANSIBrightBlueColor": "0.33725490 0.62352941 0.72941176",
    "ANSIBrightMagentaColor": "0.76862745 0.65490196 0.90588235",
    "ANSIBrightCyanColor": "0.61176471 0.81176471 0.84705882",
    "ANSIBrightWhiteColor": "0.88627451 0.87843137 0.96862745",
    "BackgroundColor": "0.13725490 0.12941176 0.21176471",
    "TextColor": "0.87843137 0.87058824 0.95686275",
    "TextBoldColor": "0.87843137 0.87058824 0.95686275",
    "CursorColor": "0.87843137 0.87058824 0.95686275",
    "SelectionColor": "0.21568627 0.20000000 0.32941176"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "duskfox"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "duskfox.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
