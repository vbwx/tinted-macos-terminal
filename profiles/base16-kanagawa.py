#!/usr/bin/python3
# Kanagawa for macOS Terminal
# License: MIT
# Scheme author: Tommaso Laurenzi (https://github.com/rebelot)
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
    "ANSIBlackColor": "0.08627451 0.08627451 0.11372549",
    "ANSIRedColor": "0.76470588 0.25098039 0.26274510",
    "ANSIGreenColor": "0.46274510 0.58039216 0.41568627",
    "ANSIYellowColor": "0.75294118 0.63921569 0.43137255",
    "ANSIBlueColor": "0.49411765 0.61176471 0.84705882",
    "ANSIMagentaColor": "0.58431373 0.49803922 0.72156863",
    "ANSICyanColor": "0.41568627 0.58431373 0.53725490",
    "ANSIWhiteColor": "0.78431373 0.75294118 0.57647059",
    "ANSIBrightBlackColor": "0.32941176 0.32941176 0.42745098",
    "ANSIBrightRedColor": "0.76470588 0.25098039 0.26274510",
    "ANSIBrightGreenColor": "0.46274510 0.58039216 0.41568627",
    "ANSIBrightYellowColor": "0.75294118 0.63921569 0.43137255",
    "ANSIBrightBlueColor": "0.49411765 0.61176471 0.84705882",
    "ANSIBrightMagentaColor": "0.58431373 0.49803922 0.72156863",
    "ANSIBrightCyanColor": "0.41568627 0.58431373 0.53725490",
    "ANSIBrightWhiteColor": "0.44313725 0.48627451 0.48627451",
    "BackgroundColor": "0.12156863 0.12156863 0.15686275",
    "TextColor": "0.86274510 0.84313725 0.72941176",
    "TextBoldColor": "0.86274510 0.84313725 0.72941176",
    "CursorColor": "0.86274510 0.84313725 0.72941176",
    "SelectionColor": "0.13333333 0.19607843 0.28627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Kanagawa"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Kanagawa.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
