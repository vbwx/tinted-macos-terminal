#!/usr/bin/python3
# Crayon Pony Fish for macOS Terminal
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
    "ANSIBlackColor": "0.16470588 0.10196078 0.10980392",
    "ANSIRedColor": "0.56470588 0.00000000 0.16470588",
    "ANSIGreenColor": "0.34117647 0.58431373 0.13725490",
    "ANSIYellowColor": "0.81176471 0.78823529 1.00000000",
    "ANSIBlueColor": "0.54509804 0.52941176 0.68627451",
    "ANSIMagentaColor": "0.40784314 0.18039216 0.31372549",
    "ANSICyanColor": "0.90980392 0.65490196 0.40000000",
    "ANSIWhiteColor": "0.40784314 0.32156863 0.34901961",
    "ANSIBrightBlackColor": "0.27843137 0.20392157 0.21960784",
    "ANSIBrightRedColor": "0.77254902 0.14117647 0.36078431",
    "ANSIBrightGreenColor": "0.55294118 1.00000000 0.33725490",
    "ANSIBrightYellowColor": "0.78039216 0.21568627 0.11372549",
    "ANSIBrightBlueColor": "0.81176471 0.78823529 1.00000000",
    "ANSIBrightMagentaColor": "0.98431373 0.42352941 0.72549020",
    "ANSIBrightCyanColor": "1.00000000 0.80784314 0.68235294",
    "ANSIBrightWhiteColor": "0.68627451 0.58039216 0.61568627",
    "BackgroundColor": "0.07843137 0.02352941 0.02745098",
    "TextColor": "0.36470588 0.28235294 0.30588235",
    "TextBoldColor": "0.36470588 0.28235294 0.30588235",
    "CursorColor": "0.36470588 0.28235294 0.30588235",
    "SelectionColor": "0.23529412 0.16470588 0.18039216"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Crayon Pony Fish"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Crayon Pony Fish.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
