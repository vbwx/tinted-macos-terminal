#!/usr/bin/python3
# Corduroy Dark for macOS Terminal
# License: MIT
# Scheme author: taysatte (https://github.com/taysatte)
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
    "ANSIBlackColor": "0.10588235 0.08235294 0.11764706",
    "ANSIRedColor": "0.90980392 0.45882353 0.54117647",
    "ANSIGreenColor": "0.33333333 0.62745098 0.62745098",
    "ANSIYellowColor": "0.94117647 0.74117647 0.61176471",
    "ANSIBlueColor": "0.86274510 0.57254902 0.63921569",
    "ANSIMagentaColor": "0.81176471 0.59607843 0.76862745",
    "ANSICyanColor": "0.94117647 0.65882353 0.60784314",
    "ANSIWhiteColor": "0.86666667 0.84705882 0.87450980",
    "ANSIBrightBlackColor": "0.49019608 0.43921569 0.50980392",
    "ANSIBrightRedColor": "0.90980392 0.45882353 0.54117647",
    "ANSIBrightGreenColor": "0.33333333 0.62745098 0.62745098",
    "ANSIBrightYellowColor": "0.94117647 0.74117647 0.61176471",
    "ANSIBrightBlueColor": "0.86274510 0.57254902 0.63921569",
    "ANSIBrightMagentaColor": "0.81176471 0.59607843 0.76862745",
    "ANSIBrightCyanColor": "0.94117647 0.65882353 0.60784314",
    "ANSIBrightWhiteColor": "0.35294118 0.31764706 0.37647059",
    "BackgroundColor": "0.07843137 0.06274510 0.08627451",
    "TextColor": "0.86666667 0.84705882 0.87450980",
    "TextBoldColor": "0.86666667 0.84705882 0.87450980",
    "CursorColor": "0.86666667 0.84705882 0.87450980",
    "SelectionColor": "0.13333333 0.10196078 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Corduroy Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Corduroy Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
