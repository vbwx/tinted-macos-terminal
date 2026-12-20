#!/usr/bin/python3
# Espresso for macOS Terminal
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
    "ANSIBlackColor": "0.20392157 0.20392157 0.20392157",
    "ANSIRedColor": "0.82352941 0.31764706 0.31764706",
    "ANSIGreenColor": "0.64705882 0.76078431 0.38039216",
    "ANSIYellowColor": "0.54117647 0.71764706 0.85098039",
    "ANSIBlueColor": "0.42352941 0.60000000 0.73333333",
    "ANSIMagentaColor": "0.81960784 0.59215686 0.85098039",
    "ANSICyanColor": "0.74509804 0.83921569 1.00000000",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.92549020",
    "ANSIBrightBlackColor": "0.47450980 0.47450980 0.47450980",
    "ANSIBrightRedColor": "0.94117647 0.04705882 0.04705882",
    "ANSIBrightGreenColor": "0.76078431 0.87843137 0.45882353",
    "ANSIBrightYellowColor": "0.88235294 0.89019608 0.54509804",
    "ANSIBrightBlueColor": "0.54117647 0.71764706 0.85098039",
    "ANSIBrightMagentaColor": "0.93725490 0.70980392 0.96862745",
    "ANSIBrightCyanColor": "0.86274510 0.95294118 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.14901961 0.14901961 0.14901961",
    "TextColor": "0.78039216 0.78039216 0.77254902",
    "TextBoldColor": "0.78039216 0.78039216 0.77254902",
    "CursorColor": "0.78039216 0.78039216 0.77254902",
    "SelectionColor": "0.32549020 0.32549020 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Espresso"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Espresso.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
