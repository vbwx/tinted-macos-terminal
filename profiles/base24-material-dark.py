#!/usr/bin/python3
# Material Dark for macOS Terminal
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
    "ANSIRedColor": "0.71764706 0.07843137 0.11764706",
    "ANSIGreenColor": "0.27058824 0.48235294 0.13725490",
    "ANSIYellowColor": "0.32549020 0.64313725 0.95294118",
    "ANSIBlueColor": "0.07450980 0.30588235 0.69803922",
    "ANSIMagentaColor": "0.33333333 0.00000000 0.52941176",
    "ANSICyanColor": "0.05490196 0.43921569 0.48627451",
    "ANSIWhiteColor": "0.93333333 0.93333333 0.93333333",
    "ANSIBrightBlackColor": "0.42745098 0.42745098 0.42745098",
    "ANSIBrightRedColor": "0.90980392 0.22745098 0.24705882",
    "ANSIBrightGreenColor": "0.47843137 0.72941176 0.22352941",
    "ANSIBrightYellowColor": "0.99607843 0.91372549 0.18039216",
    "ANSIBrightBlueColor": "0.32549020 0.64313725 0.95294118",
    "ANSIBrightMagentaColor": "0.66274510 0.30196078 0.73333333",
    "ANSIBrightCyanColor": "0.14901961 0.72941176 0.81960784",
    "ANSIBrightWhiteColor": "0.84705882 0.84705882 0.84705882",
    "BackgroundColor": "0.13333333 0.13333333 0.12941176",
    "TextColor": "0.76470588 0.76470588 0.76470588",
    "TextBoldColor": "0.76470588 0.76470588 0.76470588",
    "CursorColor": "0.76470588 0.76470588 0.76470588",
    "SelectionColor": "0.25882353 0.25882353 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Material Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Material Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
