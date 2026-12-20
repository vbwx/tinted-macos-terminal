#!/usr/bin/python3
# Tokyo Night Terminal Storm for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball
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
    "ANSIBlackColor": "0.10196078 0.10588235 0.14901961",
    "ANSIRedColor": "0.96862745 0.46274510 0.55686275",
    "ANSIGreenColor": "0.25490196 0.65098039 0.70980392",
    "ANSIYellowColor": "0.87843137 0.68627451 0.40784314",
    "ANSIBlueColor": "0.47843137 0.63529412 0.96862745",
    "ANSIMagentaColor": "0.73333333 0.60392157 0.96862745",
    "ANSICyanColor": "0.49019608 0.81176471 1.00000000",
    "ANSIWhiteColor": "0.79607843 0.80000000 0.81960784",
    "ANSIBrightBlackColor": "0.26666667 0.29411765 0.41568627",
    "ANSIBrightRedColor": "0.96862745 0.46274510 0.55686275",
    "ANSIBrightGreenColor": "0.25490196 0.65098039 0.70980392",
    "ANSIBrightYellowColor": "0.87843137 0.68627451 0.40784314",
    "ANSIBrightBlueColor": "0.47843137 0.63529412 0.96862745",
    "ANSIBrightMagentaColor": "0.73333333 0.60392157 0.96862745",
    "ANSIBrightCyanColor": "0.49019608 0.81176471 1.00000000",
    "ANSIBrightWhiteColor": "0.83529412 0.83921569 0.85882353",
    "BackgroundColor": "0.14117647 0.15686275 0.23137255",
    "TextColor": "0.47058824 0.48627451 0.60000000",
    "TextBoldColor": "0.47058824 0.48627451 0.60000000",
    "CursorColor": "0.47058824 0.48627451 0.60000000",
    "SelectionColor": "0.20392157 0.22745098 0.32156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyo Night Terminal Storm"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyo Night Terminal Storm.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
