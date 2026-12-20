#!/usr/bin/python3
# One Light for macOS Terminal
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
    "ANSIBlackColor": "0.87450980 0.87450980 0.88235294",
    "ANSIRedColor": "0.79215686 0.07058824 0.26274510",
    "ANSIGreenColor": "0.31372549 0.63137255 0.30980392",
    "ANSIYellowColor": "0.99607843 0.73333333 0.16470588",
    "ANSIBlueColor": "0.25098039 0.47058824 0.94901961",
    "ANSIMagentaColor": "0.65098039 0.14901961 0.64313725",
    "ANSICyanColor": "0.00392157 0.51764706 0.73725490",
    "ANSIWhiteColor": "0.12549020 0.13333333 0.15294118",
    "ANSIBrightBlackColor": "0.62745098 0.63137255 0.65490196",
    "ANSIBrightRedColor": "0.92549020 0.13333333 0.34509804",
    "ANSIBrightGreenColor": "0.42745098 0.71764706 0.42352941",
    "ANSIBrightYellowColor": "0.95686275 0.65490196 0.00392157",
    "ANSIBrightBlueColor": "0.43921569 0.60392157 0.96078431",
    "ANSIBrightMagentaColor": "0.81568627 0.18431373 0.80392157",
    "ANSIBrightCyanColor": "0.00392157 0.65490196 0.93725490",
    "ANSIBrightWhiteColor": "0.03529412 0.03921569 0.04313725",
    "BackgroundColor": "0.90588235 0.90588235 0.91372549",
    "TextColor": "0.21960784 0.22745098 0.25882353",
    "TextBoldColor": "0.21960784 0.22745098 0.25882353",
    "CursorColor": "0.21960784 0.22745098 0.25882353",
    "SelectionColor": "0.79215686 0.79215686 0.80784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "One Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "One Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
