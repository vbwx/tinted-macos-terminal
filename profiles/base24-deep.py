#!/usr/bin/python3
# deep for macOS Terminal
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
    "ANSIRedColor": "0.83921569 0.00000000 0.01960784",
    "ANSIGreenColor": "0.10980392 0.84705882 0.08235294",
    "ANSIYellowColor": "0.62352941 0.65882353 0.99607843",
    "ANSIBlueColor": "0.33725490 0.39607843 0.99607843",
    "ANSIMagentaColor": "0.68627451 0.31764706 0.85098039",
    "ANSICyanColor": "0.30980392 0.82352941 0.85098039",
    "ANSIWhiteColor": "0.87450980 0.87450980 0.87450980",
    "ANSIBrightBlackColor": "0.46274510 0.46274510 0.46274510",
    "ANSIBrightRedColor": "0.98431373 0.00000000 0.02352941",
    "ANSIBrightGreenColor": "0.12941176 0.99607843 0.09019608",
    "ANSIBrightYellowColor": "0.99607843 0.86274510 0.16862745",
    "ANSIBrightBlueColor": "0.62352941 0.65882353 0.99607843",
    "ANSIBrightMagentaColor": "0.87843137 0.60000000 0.99607843",
    "ANSIBrightCyanColor": "0.54901961 0.97647059 0.99607843",
    "ANSIBrightWhiteColor": "1.00000000 0.99607843 0.99607843",
    "BackgroundColor": "0.03137255 0.03137255 0.03137255",
    "TextColor": "0.73725490 0.73725490 0.73725490",
    "TextBoldColor": "0.73725490 0.73725490 0.73725490",
    "CursorColor": "0.73725490 0.73725490 0.73725490",
    "SelectionColor": "0.32549020 0.32549020 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "deep"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "deep.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
