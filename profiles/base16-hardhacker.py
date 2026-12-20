#!/usr/bin/python3
# Hardhacker for macOS Terminal
# License: MIT
# Scheme author: fe2-Nyxar, based on the https://github.com/hardhackerlabs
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
    "ANSIBlackColor": "0.17254902 0.15294118 0.21568627",
    "ANSIRedColor": "0.91372549 0.39607843 0.64705882",
    "ANSIGreenColor": "0.69411765 0.94901961 0.65490196",
    "ANSIYellowColor": "0.92156863 0.87058824 0.46274510",
    "ANSIBlueColor": "0.58431373 0.65098039 0.95686275",
    "ANSIMagentaColor": "1.00000000 0.47450980 0.77647059",
    "ANSICyanColor": "0.70196078 0.95686275 0.95294118",
    "ANSIWhiteColor": "0.94901961 0.90980392 0.94117647",
    "ANSIBrightBlackColor": "0.43137255 0.40392157 0.50196078",
    "ANSIBrightRedColor": "0.91372549 0.39607843 0.64705882",
    "ANSIBrightGreenColor": "0.69411765 0.94901961 0.65490196",
    "ANSIBrightYellowColor": "0.92156863 0.87058824 0.46274510",
    "ANSIBrightBlueColor": "0.58431373 0.65098039 0.95686275",
    "ANSIBrightMagentaColor": "1.00000000 0.47450980 0.77647059",
    "ANSIBrightCyanColor": "0.70196078 0.95686275 0.95294118",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.12941176 0.11764706 0.16470588",
    "TextColor": "0.89411765 0.87058824 0.91372549",
    "TextBoldColor": "0.89411765 0.87058824 0.91372549",
    "CursorColor": "0.89411765 0.87058824 0.91372549",
    "SelectionColor": "0.24705882 0.22352941 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hardhacker"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hardhacker.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
