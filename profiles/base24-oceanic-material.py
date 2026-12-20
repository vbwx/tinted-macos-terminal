#!/usr/bin/python3
# Oceanic Material for macOS Terminal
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.93333333 0.16470588 0.16078431",
    "ANSIGreenColor": "0.24705882 0.63921569 0.24705882",
    "ANSIYellowColor": "0.32549020 0.64313725 0.95294118",
    "ANSIBlueColor": "0.11372549 0.50196078 0.93725490",
    "ANSIMagentaColor": "0.53333333 0.00000000 0.62745098",
    "ANSICyanColor": "0.08627451 0.68235294 0.78823529",
    "ANSIWhiteColor": "0.64313725 0.64313725 0.64313725",
    "ANSIBrightBlackColor": "0.50588235 0.50588235 0.50588235",
    "ANSIBrightRedColor": "0.86274510 0.35686275 0.37647059",
    "ANSIBrightGreenColor": "0.43921569 0.74509804 0.44313725",
    "ANSIBrightYellowColor": "0.99607843 0.94117647 0.38823529",
    "ANSIBrightBlueColor": "0.32549020 0.64313725 0.95294118",
    "ANSIBrightMagentaColor": "0.66274510 0.30196078 0.73333333",
    "ANSIBrightCyanColor": "0.25882353 0.77647059 0.85098039",
    "ANSIBrightWhiteColor": "1.00000000 0.99607843 0.99607843",
    "BackgroundColor": "0.10980392 0.14901961 0.16862745",
    "TextColor": "0.59607843 0.59607843 0.59607843",
    "TextBoldColor": "0.59607843 0.59607843 0.59607843",
    "CursorColor": "0.59607843 0.59607843 0.59607843",
    "SelectionColor": "0.46274510 0.46274510 0.46274510"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Oceanic Material"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Oceanic Material.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
