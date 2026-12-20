#!/usr/bin/python3
# Red Alert for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.83529412 0.18039216 0.30196078",
    "ANSIGreenColor": "0.44313725 0.74509804 0.41960784",
    "ANSIYellowColor": "0.39607843 0.66274510 0.94117647",
    "ANSIBlueColor": "0.27843137 0.60784314 0.92941176",
    "ANSIMagentaColor": "0.90980392 0.47058824 0.83921569",
    "ANSICyanColor": "0.41960784 0.74509804 0.72156863",
    "ANSIWhiteColor": "0.83921569 0.83921569 0.83921569",
    "ANSIBrightBlackColor": "0.32156863 0.32156863 0.32156863",
    "ANSIBrightRedColor": "0.87843137 0.14117647 0.32549020",
    "ANSIBrightGreenColor": "0.68627451 0.94117647 0.54509804",
    "ANSIBrightYellowColor": "0.87450980 0.86666667 0.71764706",
    "ANSIBrightBlueColor": "0.39607843 0.66274510 0.94117647",
    "ANSIBrightMagentaColor": "0.86666667 0.71764706 0.87450980",
    "ANSIBrightCyanColor": "0.71764706 0.87450980 0.86666667",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.46274510 0.14117647 0.13725490",
    "TextColor": "0.66666667 0.66666667 0.66666667",
    "TextBoldColor": "0.66666667 0.66666667 0.66666667",
    "CursorColor": "0.66666667 0.66666667 0.66666667",
    "SelectionColor": "0.14901961 0.14901961 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Red Alert"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Red Alert.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
