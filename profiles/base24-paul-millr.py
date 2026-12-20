#!/usr/bin/python3
# Paul Millr for macOS Terminal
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
    "ANSIBlackColor": "0.16470588 0.16470588 0.16470588",
    "ANSIRedColor": "1.00000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.47450980 1.00000000 0.05882353",
    "ANSIYellowColor": "0.43921569 0.60392157 0.92941176",
    "ANSIBlueColor": "0.21960784 0.41960784 0.84313725",
    "ANSIMagentaColor": "0.70196078 0.28627451 0.74509804",
    "ANSICyanColor": "0.40000000 0.80000000 1.00000000",
    "ANSIWhiteColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightBlackColor": "0.48235294 0.48235294 0.48235294",
    "ANSIBrightRedColor": "1.00000000 0.00000000 0.50196078",
    "ANSIBrightGreenColor": "0.40000000 1.00000000 0.40000000",
    "ANSIBrightYellowColor": "0.95294118 0.83921569 0.30588235",
    "ANSIBrightBlueColor": "0.43921569 0.60392157 0.92941176",
    "ANSIBrightMagentaColor": "0.85882353 0.40392157 0.90196078",
    "ANSIBrightCyanColor": "0.47450980 0.87450980 0.94901961",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.64705882 0.64705882 0.64705882",
    "TextBoldColor": "0.64705882 0.64705882 0.64705882",
    "CursorColor": "0.64705882 0.64705882 0.64705882",
    "SelectionColor": "0.40000000 0.40000000 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Paul Millr"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Paul Millr.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
