#!/usr/bin/python3
# Tinta for macOS Terminal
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
    "ANSIBlackColor": "0.12549020 0.12549020 0.13725490",
    "ANSIRedColor": "0.81568627 0.44705882 0.41568627",
    "ANSIGreenColor": "0.60392157 0.65882353 0.56470588",
    "ANSIYellowColor": "0.78431373 0.72156863 0.41568627",
    "ANSIBlueColor": "0.54117647 0.60392157 0.69019608",
    "ANSIMagentaColor": "0.69019608 0.62745098 0.72156863",
    "ANSICyanColor": "0.50196078 0.72156863 0.70588235",
    "ANSIWhiteColor": "0.89019608 0.88235294 0.85882353",
    "ANSIBrightBlackColor": "0.38431373 0.38431373 0.41568627",
    "ANSIBrightRedColor": "0.81568627 0.44705882 0.41568627",
    "ANSIBrightGreenColor": "0.60392157 0.65882353 0.56470588",
    "ANSIBrightYellowColor": "0.78431373 0.72156863 0.41568627",
    "ANSIBrightBlueColor": "0.54117647 0.60392157 0.69019608",
    "ANSIBrightMagentaColor": "0.69019608 0.62745098 0.72156863",
    "ANSIBrightCyanColor": "0.50196078 0.72156863 0.70588235",
    "ANSIBrightWhiteColor": "0.93333333 0.92549020 0.90196078",
    "BackgroundColor": "0.06274510 0.06274510 0.07058824",
    "TextColor": "0.84705882 0.83921569 0.81568627",
    "TextBoldColor": "0.84705882 0.83921569 0.81568627",
    "CursorColor": "0.84705882 0.83921569 0.81568627",
    "SelectionColor": "0.17254902 0.17254902 0.18823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tinta"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tinta.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
