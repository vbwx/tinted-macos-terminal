#!/usr/bin/python3
# London Tube for macOS Terminal
# License: MIT
# Scheme author: Jan T. Sott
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
    "ANSIBlackColor": "0.10980392 0.24705882 0.58431373",
    "ANSIRedColor": "0.93333333 0.18039216 0.14117647",
    "ANSIGreenColor": "0.00000000 0.52156863 0.24313725",
    "ANSIYellowColor": "1.00000000 0.82352941 0.01568627",
    "ANSIBlueColor": "0.00000000 0.61568627 0.86274510",
    "ANSIMagentaColor": "0.59607843 0.00000000 0.36470588",
    "ANSICyanColor": "0.52156863 0.80784314 0.73725490",
    "ANSIWhiteColor": "0.90588235 0.90588235 0.90980392",
    "ANSIBrightBlackColor": "0.45098039 0.44313725 0.44313725",
    "ANSIBrightRedColor": "0.93333333 0.18039216 0.14117647",
    "ANSIBrightGreenColor": "0.00000000 0.52156863 0.24313725",
    "ANSIBrightYellowColor": "1.00000000 0.82352941 0.01568627",
    "ANSIBrightBlueColor": "0.00000000 0.61568627 0.86274510",
    "ANSIBrightMagentaColor": "0.59607843 0.00000000 0.36470588",
    "ANSIBrightCyanColor": "0.52156863 0.80784314 0.73725490",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.13725490 0.12156863 0.12549020",
    "TextColor": "0.85098039 0.84705882 0.84705882",
    "TextBoldColor": "0.85098039 0.84705882 0.84705882",
    "CursorColor": "0.85098039 0.84705882 0.84705882",
    "SelectionColor": "0.35294118 0.34117647 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "London Tube"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "London Tube.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
