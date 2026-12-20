#!/usr/bin/python3
# Horizon Dark for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball (http://github.com/michael-ball/)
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
    "ANSIBlackColor": "0.13725490 0.14509804 0.18823529",
    "ANSIRedColor": "0.91372549 0.23529412 0.34509804",
    "ANSIGreenColor": "0.93725490 0.68627451 0.55686275",
    "ANSIYellowColor": "0.93725490 0.72549020 0.57647059",
    "ANSIBlueColor": "0.87450980 0.32156863 0.45098039",
    "ANSIMagentaColor": "0.69019608 0.44705882 0.81960784",
    "ANSICyanColor": "0.14117647 0.65882353 0.70588235",
    "ANSIWhiteColor": "0.86274510 0.87450980 0.89411765",
    "ANSIBrightBlackColor": "0.43529412 0.43529412 0.43921569",
    "ANSIBrightRedColor": "0.91372549 0.23529412 0.34509804",
    "ANSIBrightGreenColor": "0.93725490 0.68627451 0.55686275",
    "ANSIBrightYellowColor": "0.93725490 0.72549020 0.57647059",
    "ANSIBrightBlueColor": "0.87450980 0.32156863 0.45098039",
    "ANSIBrightMagentaColor": "0.69019608 0.44705882 0.81960784",
    "ANSIBrightCyanColor": "0.14117647 0.65882353 0.70588235",
    "ANSIBrightWhiteColor": "0.89019608 0.90196078 0.93333333",
    "BackgroundColor": "0.10980392 0.11764706 0.14901961",
    "TextColor": "0.79607843 0.80784314 0.81568627",
    "TextBoldColor": "0.79607843 0.80784314 0.81568627",
    "CursorColor": "0.79607843 0.80784314 0.81568627",
    "SelectionColor": "0.18039216 0.18823529 0.24313725"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Horizon Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Horizon Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
