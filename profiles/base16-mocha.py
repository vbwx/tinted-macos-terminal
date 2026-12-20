#!/usr/bin/python3
# Mocha for macOS Terminal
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
    "ANSIBlackColor": "0.32549020 0.27450980 0.21176471",
    "ANSIRedColor": "0.79607843 0.37647059 0.46666667",
    "ANSIGreenColor": "0.74509804 0.70980392 0.35686275",
    "ANSIYellowColor": "0.95686275 0.73725490 0.52941176",
    "ANSIBlueColor": "0.54117647 0.70196078 0.70980392",
    "ANSIMagentaColor": "0.65882353 0.60784314 0.72549020",
    "ANSICyanColor": "0.48235294 0.74117647 0.64313725",
    "ANSIWhiteColor": "0.91372549 0.88235294 0.86666667",
    "ANSIBrightBlackColor": "0.49411765 0.43921569 0.35294118",
    "ANSIBrightRedColor": "0.79607843 0.37647059 0.46666667",
    "ANSIBrightGreenColor": "0.74509804 0.70980392 0.35686275",
    "ANSIBrightYellowColor": "0.95686275 0.73725490 0.52941176",
    "ANSIBrightBlueColor": "0.54117647 0.70196078 0.70980392",
    "ANSIBrightMagentaColor": "0.65882353 0.60784314 0.72549020",
    "ANSIBrightCyanColor": "0.48235294 0.74117647 0.64313725",
    "ANSIBrightWhiteColor": "0.96078431 0.93333333 0.92156863",
    "BackgroundColor": "0.23137255 0.19607843 0.15686275",
    "TextColor": "0.81568627 0.78431373 0.77647059",
    "TextBoldColor": "0.81568627 0.78431373 0.77647059",
    "CursorColor": "0.81568627 0.78431373 0.77647059",
    "SelectionColor": "0.39215686 0.32156863 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mocha"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mocha.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
