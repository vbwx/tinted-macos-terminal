#!/usr/bin/python3
# 3024 Night for macOS Terminal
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
    "ANSIBlackColor": "0.03529412 0.01176471 0.00000000",
    "ANSIRedColor": "0.85882353 0.17647059 0.12549020",
    "ANSIGreenColor": "0.00392157 0.63529412 0.32156863",
    "ANSIYellowColor": "0.50196078 0.49019608 0.48627451",
    "ANSIBlueColor": "0.00392157 0.62745098 0.89411765",
    "ANSIMagentaColor": "0.63137255 0.41568627 0.58039216",
    "ANSICyanColor": "0.70980392 0.89411765 0.95686275",
    "ANSIWhiteColor": "0.64705882 0.63529412 0.63529412",
    "ANSIBrightBlackColor": "0.43137255 0.41568627 0.40784314",
    "ANSIBrightRedColor": "0.90980392 0.73333333 0.81568627",
    "ANSIBrightGreenColor": "0.22745098 0.20392157 0.19607843",
    "ANSIBrightYellowColor": "0.29019608 0.27058824 0.26274510",
    "ANSIBrightBlueColor": "0.50196078 0.49019608 0.48627451",
    "ANSIBrightMagentaColor": "0.83921569 0.83529412 0.83137255",
    "ANSIBrightCyanColor": "0.80392157 0.67058824 0.32549020",
    "ANSIBrightWhiteColor": "0.96862745 0.96862745 0.96862745",
    "BackgroundColor": "0.03529412 0.01176471 0.00000000",
    "TextColor": "0.57254902 0.56078431 0.55686275",
    "TextBoldColor": "0.57254902 0.56078431 0.55686275",
    "CursorColor": "0.57254902 0.56078431 0.55686275",
    "SelectionColor": "0.36078431 0.34509804 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "3024 Night"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "3024 Night.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
