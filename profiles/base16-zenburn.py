#!/usr/bin/python3
# Zenburn for macOS Terminal
# License: MIT
# Scheme author: elnawe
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
    "ANSIBlackColor": "0.25098039 0.25098039 0.25098039",
    "ANSIRedColor": "0.86274510 0.63921569 0.63921569",
    "ANSIGreenColor": "0.37254902 0.49803922 0.37254902",
    "ANSIYellowColor": "0.87843137 0.81176471 0.62352941",
    "ANSIBlueColor": "0.48627451 0.72156863 0.73333333",
    "ANSIMagentaColor": "0.86274510 0.54901961 0.76470588",
    "ANSICyanColor": "0.57647059 0.87843137 0.89019608",
    "ANSIWhiteColor": "0.75294118 0.75294118 0.75294118",
    "ANSIBrightBlackColor": "0.43529412 0.43529412 0.43529412",
    "ANSIBrightRedColor": "0.86274510 0.63921569 0.63921569",
    "ANSIBrightGreenColor": "0.37254902 0.49803922 0.37254902",
    "ANSIBrightYellowColor": "0.87843137 0.81176471 0.62352941",
    "ANSIBrightBlueColor": "0.48627451 0.72156863 0.73333333",
    "ANSIBrightMagentaColor": "0.86274510 0.54901961 0.76470588",
    "ANSIBrightCyanColor": "0.57647059 0.87843137 0.89019608",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.21960784 0.21960784 0.21960784",
    "TextColor": "0.86274510 0.86274510 0.80000000",
    "TextBoldColor": "0.86274510 0.86274510 0.80000000",
    "CursorColor": "0.86274510 0.86274510 0.80000000",
    "SelectionColor": "0.37647059 0.37647059 0.37647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Zenburn"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Zenburn.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
