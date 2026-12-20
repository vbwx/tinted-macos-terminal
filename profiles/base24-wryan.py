#!/usr/bin/python3
# Wryan for macOS Terminal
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
    "ANSIBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIRedColor": "0.54901961 0.27450980 0.39607843",
    "ANSIGreenColor": "0.15686275 0.45098039 0.45098039",
    "ANSIYellowColor": "0.27843137 0.47843137 0.70196078",
    "ANSIBlueColor": "0.22352941 0.33333333 0.45098039",
    "ANSIMagentaColor": "0.36862745 0.27450980 0.54901961",
    "ANSICyanColor": "0.19215686 0.39607843 0.54901961",
    "ANSIWhiteColor": "0.53725490 0.61176471 0.63137255",
    "ANSIBrightBlackColor": "0.31372549 0.32941176 0.33725490",
    "ANSIBrightRedColor": "0.74901961 0.30196078 0.50196078",
    "ANSIBrightGreenColor": "0.32549020 0.65098039 0.65098039",
    "ANSIBrightYellowColor": "0.61960784 0.61960784 0.79607843",
    "ANSIBrightBlueColor": "0.27843137 0.47843137 0.70196078",
    "ANSIBrightMagentaColor": "0.49411765 0.38431373 0.70196078",
    "ANSIBrightCyanColor": "0.37647059 0.58823529 0.74901961",
    "ANSIBrightWhiteColor": "0.75294118 0.75294118 0.75294118",
    "BackgroundColor": "0.06274510 0.06274510 0.06274510",
    "TextColor": "0.46274510 0.51764706 0.53333333",
    "TextBoldColor": "0.46274510 0.51764706 0.53333333",
    "CursorColor": "0.46274510 0.51764706 0.53333333",
    "SelectionColor": "0.23921569 0.23921569 0.23921569"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Wryan"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Wryan.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
