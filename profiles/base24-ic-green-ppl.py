#!/usr/bin/python3
# IC-Green-PPL for macOS Terminal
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
    "ANSIBlackColor": "0.00392157 0.26666667 0.00392157",
    "ANSIRedColor": "0.99607843 0.14901961 0.20784314",
    "ANSIGreenColor": "0.25490196 0.65098039 0.21960784",
    "ANSIYellowColor": "0.18039216 0.98039216 0.92156863",
    "ANSIBlueColor": "0.18039216 0.76470588 0.72549020",
    "ANSIMagentaColor": "0.31372549 0.62745098 0.58823529",
    "ANSICyanColor": "0.23529412 0.62745098 0.47058824",
    "ANSIWhiteColor": "0.90196078 0.99607843 0.94901961",
    "ANSIBrightBlackColor": "0.23137255 0.51764706 0.24313725",
    "ANSIBrightRedColor": "0.70588235 0.98039216 0.36078431",
    "ANSIBrightGreenColor": "0.68235294 0.98039216 0.52549020",
    "ANSIBrightYellowColor": "0.85490196 0.98039216 0.52941176",
    "ANSIBrightBlueColor": "0.18039216 0.98039216 0.92156863",
    "ANSIBrightMagentaColor": "0.31372549 0.98039216 0.98039216",
    "ANSIBrightCyanColor": "0.23529412 0.98039216 0.78431373",
    "ANSIBrightWhiteColor": "0.87843137 0.94509804 0.86274510",
    "BackgroundColor": "0.17254902 0.17254902 0.17254902",
    "TextColor": "0.67843137 0.83529412 0.71372549",
    "TextBoldColor": "0.67843137 0.83529412 0.71372549",
    "CursorColor": "0.67843137 0.83529412 0.71372549",
    "SelectionColor": "0.00784314 0.36078431 0.00784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "IC-Green-PPL"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "IC-Green-PPL.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
