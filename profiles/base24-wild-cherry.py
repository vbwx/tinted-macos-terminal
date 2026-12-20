#!/usr/bin/python3
# Wild Cherry for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.01960784 0.02352941",
    "ANSIRedColor": "0.85098039 0.25098039 0.52156863",
    "ANSIGreenColor": "0.16470588 0.69803922 0.31372549",
    "ANSIYellowColor": "0.18431373 0.54509804 0.72549020",
    "ANSIBlueColor": "0.53333333 0.23529412 0.86274510",
    "ANSIMagentaColor": "0.92549020 0.92549020 0.92549020",
    "ANSICyanColor": "0.75686275 0.72156863 0.71764706",
    "ANSIWhiteColor": "1.00000000 0.97254902 0.86666667",
    "ANSIBrightBlackColor": "0.24705882 0.70196078 0.80784314",
    "ANSIBrightRedColor": "0.85490196 0.41960784 0.67058824",
    "ANSIBrightGreenColor": "0.95686275 0.85882353 0.64705882",
    "ANSIBrightYellowColor": "0.91764706 0.75294118 0.40000000",
    "ANSIBrightBlueColor": "0.18431373 0.54509804 0.72549020",
    "ANSIBrightMagentaColor": "0.68235294 0.38823529 0.41960784",
    "ANSIBrightCyanColor": "1.00000000 0.56862745 0.61568627",
    "ANSIBrightWhiteColor": "0.89411765 0.51372549 0.55294118",
    "BackgroundColor": "0.12156863 0.08627451 0.14901961",
    "TextColor": "0.74901961 0.88235294 0.84705882",
    "TextBoldColor": "0.74901961 0.88235294 0.84705882",
    "CursorColor": "0.74901961 0.88235294 0.84705882",
    "SelectionColor": "0.00000000 0.61176471 0.78823529"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Wild Cherry"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Wild Cherry.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
