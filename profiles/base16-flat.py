#!/usr/bin/python3
# Flat for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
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
    "ANSIBlackColor": "0.20392157 0.28627451 0.36862745",
    "ANSIRedColor": "0.90588235 0.29803922 0.23529412",
    "ANSIGreenColor": "0.18039216 0.80000000 0.44313725",
    "ANSIYellowColor": "0.94509804 0.76862745 0.05882353",
    "ANSIBlueColor": "0.20392157 0.59607843 0.85882353",
    "ANSIMagentaColor": "0.60784314 0.34901961 0.71372549",
    "ANSICyanColor": "0.10196078 0.73725490 0.61176471",
    "ANSIWhiteColor": "0.96078431 0.96078431 0.96078431",
    "ANSIBrightBlackColor": "0.58431373 0.64705882 0.65098039",
    "ANSIBrightRedColor": "0.90588235 0.29803922 0.23529412",
    "ANSIBrightGreenColor": "0.18039216 0.80000000 0.44313725",
    "ANSIBrightYellowColor": "0.94509804 0.76862745 0.05882353",
    "ANSIBrightBlueColor": "0.20392157 0.59607843 0.85882353",
    "ANSIBrightMagentaColor": "0.60784314 0.34901961 0.71372549",
    "ANSIBrightCyanColor": "0.10196078 0.73725490 0.61176471",
    "ANSIBrightWhiteColor": "0.92549020 0.94117647 0.94509804",
    "BackgroundColor": "0.17254902 0.24313725 0.31372549",
    "TextColor": "0.87843137 0.87843137 0.87843137",
    "TextBoldColor": "0.87843137 0.87843137 0.87843137",
    "CursorColor": "0.87843137 0.87843137 0.87843137",
    "SelectionColor": "0.49803922 0.54901961 0.55294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Flat"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Flat.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
