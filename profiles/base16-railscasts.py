#!/usr/bin/python3
# Railscasts for macOS Terminal
# License: MIT
# Scheme author: Ryan Bates (http://railscasts.com)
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
    "ANSIBlackColor": "0.15294118 0.16078431 0.20784314",
    "ANSIRedColor": "0.85490196 0.28627451 0.22352941",
    "ANSIGreenColor": "0.64705882 0.76078431 0.38039216",
    "ANSIYellowColor": "1.00000000 0.77647059 0.42745098",
    "ANSIBlueColor": "0.42745098 0.61176471 0.74509804",
    "ANSIMagentaColor": "0.71372549 0.70196078 0.92156863",
    "ANSICyanColor": "0.31764706 0.62352941 0.31372549",
    "ANSIWhiteColor": "0.95686275 0.94509804 0.92941176",
    "ANSIBrightBlackColor": "0.35294118 0.39215686 0.49411765",
    "ANSIBrightRedColor": "0.85490196 0.28627451 0.22352941",
    "ANSIBrightGreenColor": "0.64705882 0.76078431 0.38039216",
    "ANSIBrightYellowColor": "1.00000000 0.77647059 0.42745098",
    "ANSIBrightBlueColor": "0.42745098 0.61176471 0.74509804",
    "ANSIBrightMagentaColor": "0.71372549 0.70196078 0.92156863",
    "ANSIBrightCyanColor": "0.31764706 0.62352941 0.31372549",
    "ANSIBrightWhiteColor": "0.97647059 0.96862745 0.95294118",
    "BackgroundColor": "0.16862745 0.16862745 0.16862745",
    "TextColor": "0.90196078 0.88235294 0.86274510",
    "TextBoldColor": "0.90196078 0.88235294 0.86274510",
    "CursorColor": "0.90196078 0.88235294 0.86274510",
    "SelectionColor": "0.22745098 0.25098039 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Railscasts"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Railscasts.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
