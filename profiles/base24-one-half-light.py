#!/usr/bin/python3
# One Half Light for macOS Terminal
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
    "ANSIBlackColor": "0.21568627 0.22352941 0.25882353",
    "ANSIRedColor": "0.89411765 0.33725490 0.28627451",
    "ANSIGreenColor": "0.30980392 0.63137255 0.30980392",
    "ANSIYellowColor": "0.75294118 0.66666667 0.00000000",
    "ANSIBlueColor": "0.00000000 0.51764706 0.73725490",
    "ANSIMagentaColor": "0.65098039 0.14509804 0.64313725",
    "ANSICyanColor": "0.03529412 0.58823529 0.70196078",
    "ANSIWhiteColor": "0.98039216 0.98039216 0.98039216",
    "ANSIBrightBlackColor": "0.47450980 0.48627451 0.51764706",
    "ANSIBrightRedColor": "0.87450980 0.42352941 0.45882353",
    "ANSIBrightGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIBrightYellowColor": "0.89411765 0.75294118 0.47843137",
    "ANSIBrightBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIBrightMagentaColor": "0.77254902 0.46666667 0.86666667",
    "ANSIBrightCyanColor": "0.33725490 0.70980392 0.75686275",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16470588 0.16862745 0.19607843",
    "TextColor": "0.81176471 0.81568627 0.82352941",
    "TextBoldColor": "0.81176471 0.81568627 0.82352941",
    "CursorColor": "0.81176471 0.81568627 0.82352941",
    "SelectionColor": "0.30980392 0.32156863 0.36470588"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "One Half Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "One Half Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
