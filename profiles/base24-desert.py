#!/usr/bin/python3
# Desert for macOS Terminal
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
    "ANSIBlackColor": "0.30196078 0.30196078 0.30196078",
    "ANSIRedColor": "1.00000000 0.16862745 0.16862745",
    "ANSIGreenColor": "0.59607843 0.98431373 0.59607843",
    "ANSIYellowColor": "0.52941176 0.80784314 1.00000000",
    "ANSIBlueColor": "0.80392157 0.52156863 0.24705882",
    "ANSIMagentaColor": "1.00000000 0.87058824 0.67843137",
    "ANSICyanColor": "1.00000000 0.62745098 0.62745098",
    "ANSIWhiteColor": "0.96078431 0.87058824 0.70196078",
    "ANSIBrightBlackColor": "0.49019608 0.46666667 0.42352941",
    "ANSIBrightRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIBrightGreenColor": "0.33333333 1.00000000 0.33333333",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.33333333",
    "ANSIBrightBlueColor": "0.52941176 0.80784314 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.33333333 1.00000000",
    "ANSIBrightCyanColor": "1.00000000 0.84313725 0.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.20000000 0.20000000 0.20000000",
    "TextColor": "0.80392157 0.73333333 0.60784314",
    "TextBoldColor": "0.80392157 0.73333333 0.60784314",
    "CursorColor": "0.80392157 0.73333333 0.60784314",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Desert"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Desert.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
