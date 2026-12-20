#!/usr/bin/python3
# Slate for macOS Terminal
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
    "ANSIBlackColor": "0.12941176 0.12941176 0.12941176",
    "ANSIRedColor": "0.88235294 0.65490196 0.74901961",
    "ANSIGreenColor": "0.50196078 0.84313725 0.47058824",
    "ANSIYellowColor": "0.47450980 0.68627451 0.82352941",
    "ANSIBlueColor": "0.14509804 0.29019608 0.28627451",
    "ANSIMagentaColor": "0.63921569 0.50196078 0.82745098",
    "ANSICyanColor": "0.07843137 0.67058824 0.61176471",
    "ANSIWhiteColor": "0.00784314 0.76862745 0.87843137",
    "ANSIBrightBlackColor": "0.75294118 0.94509804 0.97254902",
    "ANSIBrightRedColor": "1.00000000 0.80000000 0.84705882",
    "ANSIBrightGreenColor": "0.74117647 1.00000000 0.65882353",
    "ANSIBrightYellowColor": "0.81568627 0.79607843 0.78823529",
    "ANSIBrightBlueColor": "0.47450980 0.68627451 0.82352941",
    "ANSIBrightMagentaColor": "0.76862745 0.65490196 0.84705882",
    "ANSIBrightCyanColor": "0.54509804 0.87058824 0.87843137",
    "ANSIBrightWhiteColor": "0.87843137 0.87843137 0.87843137",
    "BackgroundColor": "0.12941176 0.12941176 0.12941176",
    "TextColor": "0.25882353 0.82745098 0.90980392",
    "TextBoldColor": "0.25882353 0.82745098 0.90980392",
    "CursorColor": "0.25882353 0.82745098 0.90980392",
    "SelectionColor": "1.00000000 1.00000000 1.00000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Slate"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Slate.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
