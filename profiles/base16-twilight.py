#!/usr/bin/python3
# Twilight for macOS Terminal
# License: MIT
# Scheme author: David Hart (https://github.com/hartbit)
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
    "ANSIBlackColor": "0.19607843 0.20784314 0.21568627",
    "ANSIRedColor": "0.81176471 0.41568627 0.29803922",
    "ANSIGreenColor": "0.56078431 0.61568627 0.41568627",
    "ANSIYellowColor": "0.97647059 0.93333333 0.59607843",
    "ANSIBlueColor": "0.45882353 0.52941176 0.65098039",
    "ANSIMagentaColor": "0.60784314 0.52156863 0.61568627",
    "ANSICyanColor": "0.68627451 0.76862745 0.85882353",
    "ANSIWhiteColor": "0.76470588 0.76470588 0.76470588",
    "ANSIBrightBlackColor": "0.37254902 0.35294118 0.37647059",
    "ANSIBrightRedColor": "0.81176471 0.41568627 0.29803922",
    "ANSIBrightGreenColor": "0.56078431 0.61568627 0.41568627",
    "ANSIBrightYellowColor": "0.97647059 0.93333333 0.59607843",
    "ANSIBrightBlueColor": "0.45882353 0.52941176 0.65098039",
    "ANSIBrightMagentaColor": "0.60784314 0.52156863 0.61568627",
    "ANSIBrightCyanColor": "0.68627451 0.76862745 0.85882353",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.11764706 0.11764706 0.11764706",
    "TextColor": "0.65490196 0.65490196 0.65490196",
    "TextBoldColor": "0.65490196 0.65490196 0.65490196",
    "CursorColor": "0.65490196 0.65490196 0.65490196",
    "SelectionColor": "0.27450980 0.29411765 0.31372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Twilight"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Twilight.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
