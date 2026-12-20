#!/usr/bin/python3
# Espresso Libre for macOS Terminal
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
    "ANSIRedColor": "0.80000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.10196078 0.57254902 0.10980392",
    "ANSIYellowColor": "0.26274510 0.65882353 0.92941176",
    "ANSIBlueColor": "0.00000000 0.40000000 1.00000000",
    "ANSIMagentaColor": "0.77254902 0.39607843 0.41960784",
    "ANSICyanColor": "0.01960784 0.59607843 0.60392157",
    "ANSIWhiteColor": "0.82745098 0.84313725 0.81176471",
    "ANSIBrightBlackColor": "0.45098039 0.46666667 0.44705882",
    "ANSIBrightRedColor": "0.93725490 0.15686275 0.15686275",
    "ANSIBrightGreenColor": "0.60392157 1.00000000 0.52941176",
    "ANSIBrightYellowColor": "1.00000000 0.98039216 0.36078431",
    "ANSIBrightBlueColor": "0.26274510 0.65882353 0.92941176",
    "ANSIBrightMagentaColor": "1.00000000 0.50196078 0.53725490",
    "ANSIBrightCyanColor": "0.20392157 0.88627451 0.88627451",
    "ANSIBrightWhiteColor": "0.92941176 0.92941176 0.92549020",
    "BackgroundColor": "0.16470588 0.12941176 0.10980392",
    "TextColor": "0.70196078 0.71764706 0.69019608",
    "TextBoldColor": "0.70196078 0.71764706 0.69019608",
    "CursorColor": "0.70196078 0.71764706 0.69019608",
    "SelectionColor": "0.32941176 0.34117647 0.32549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Espresso Libre"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Espresso Libre.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
