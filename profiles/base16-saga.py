#!/usr/bin/python3
# SAGA for macOS Terminal
# License: MIT
# Scheme author: https://github.com/SAGAtheme/SAGA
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
    "ANSIBlackColor": "0.03921569 0.06274510 0.07843137",
    "ANSIRedColor": "1.00000000 0.83137255 0.91372549",
    "ANSIGreenColor": "0.96862745 0.86666667 1.00000000",
    "ANSIYellowColor": "0.98431373 0.92156863 0.78431373",
    "ANSIBlueColor": "0.78823529 1.00000000 0.96862745",
    "ANSIMagentaColor": "0.86274510 0.76470588 0.97647059",
    "ANSICyanColor": "0.77254902 0.92941176 0.75686275",
    "ANSIWhiteColor": "0.97254902 0.91764706 0.90588235",
    "ANSIBrightBlackColor": "0.07843137 0.12156863 0.15294118",
    "ANSIBrightRedColor": "1.00000000 0.83137255 0.91372549",
    "ANSIBrightGreenColor": "0.96862745 0.86666667 1.00000000",
    "ANSIBrightYellowColor": "0.98431373 0.92156863 0.78431373",
    "ANSIBrightBlueColor": "0.78823529 1.00000000 0.96862745",
    "ANSIBrightMagentaColor": "0.86274510 0.76470588 0.97647059",
    "ANSIBrightCyanColor": "0.77254902 0.92941176 0.75686275",
    "ANSIBrightWhiteColor": "0.80000000 0.82745098 0.99607843",
    "BackgroundColor": "0.01960784 0.03137255 0.03921569",
    "TextColor": "0.86274510 0.88627451 0.96862745",
    "TextBoldColor": "0.86274510 0.88627451 0.96862745",
    "CursorColor": "0.86274510 0.88627451 0.96862745",
    "SelectionColor": "0.05882353 0.09411765 0.11764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "SAGA"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "SAGA.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
