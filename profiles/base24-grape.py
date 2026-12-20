#!/usr/bin/python3
# Grape for macOS Terminal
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
    "ANSIBlackColor": "0.17647059 0.15686275 0.24313725",
    "ANSIRedColor": "0.92549020 0.12941176 0.37647059",
    "ANSIGreenColor": "0.12156863 0.66274510 0.10588235",
    "ANSIYellowColor": "0.66274510 0.73333333 0.92156863",
    "ANSIBlueColor": "0.28235294 0.48627451 0.95686275",
    "ANSIMagentaColor": "0.54901961 0.20784314 0.78431373",
    "ANSICyanColor": "0.22745098 0.86666667 0.92941176",
    "ANSIWhiteColor": "0.61960784 0.61960784 0.62745098",
    "ANSIBrightBlackColor": "0.41176471 0.38823529 0.46666667",
    "ANSIBrightRedColor": "0.94117647 0.44313725 0.60392157",
    "ANSIBrightGreenColor": "0.32156863 0.66274510 0.36470588",
    "ANSIBrightYellowColor": "0.69803922 0.86274510 0.52941176",
    "ANSIBrightBlueColor": "0.66274510 0.73333333 0.92156863",
    "ANSIBrightMagentaColor": "0.67450980 0.50588235 0.75686275",
    "ANSIBrightCyanColor": "0.61176471 0.89019608 0.91764706",
    "ANSIBrightWhiteColor": "0.63137255 0.53333333 0.96862745",
    "BackgroundColor": "0.08627451 0.07843137 0.13725490",
    "TextColor": "0.54901961 0.54117647 0.57254902",
    "TextBoldColor": "0.54901961 0.54117647 0.57254902",
    "CursorColor": "0.54901961 0.54117647 0.57254902",
    "SelectionColor": "0.34509804 0.31372549 0.41568627"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Grape"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Grape.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
