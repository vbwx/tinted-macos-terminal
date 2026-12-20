#!/usr/bin/python3
# Vibrant Ink for macOS Terminal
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
    "ANSIBlackColor": "0.52941176 0.52941176 0.52941176",
    "ANSIRedColor": "1.00000000 0.40000000 0.00000000",
    "ANSIGreenColor": "0.80000000 1.00000000 0.01568627",
    "ANSIYellowColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBlueColor": "0.26666667 0.70196078 0.80000000",
    "ANSIMagentaColor": "0.60000000 0.20000000 0.80000000",
    "ANSICyanColor": "0.26666667 0.70196078 0.80000000",
    "ANSIWhiteColor": "0.96078431 0.96078431 0.96078431",
    "ANSIBrightBlackColor": "0.49019608 0.49019608 0.49019608",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 1.00000000 0.00000000",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.00000000 1.00000000",
    "ANSIBrightCyanColor": "0.00000000 1.00000000 1.00000000",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.80392157 0.80392157 0.80392157",
    "TextBoldColor": "0.80392157 0.80392157 0.80392157",
    "CursorColor": "0.80392157 0.80392157 0.80392157",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Vibrant Ink"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Vibrant Ink.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
