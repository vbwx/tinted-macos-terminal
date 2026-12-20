#!/usr/bin/python3
# Sea Shells for macOS Terminal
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
    "ANSIBlackColor": "0.09019608 0.21960784 0.29803922",
    "ANSIRedColor": "0.81960784 0.31372549 0.13725490",
    "ANSIGreenColor": "0.00784314 0.48627451 0.60784314",
    "ANSIYellowColor": "0.10588235 0.73725490 0.86666667",
    "ANSIBlueColor": "0.11764706 0.28627451 0.31372549",
    "ANSIMagentaColor": "0.40784314 0.82745098 0.94509804",
    "ANSICyanColor": "0.31372549 0.63921569 0.70980392",
    "ANSIWhiteColor": "0.87058824 0.72156863 0.55294118",
    "ANSIBrightBlackColor": "0.41176471 0.40000000 0.37647059",
    "ANSIBrightRedColor": "0.82745098 0.52549020 0.46666667",
    "ANSIBrightGreenColor": "0.38039216 0.54901961 0.59607843",
    "ANSIBrightYellowColor": "0.99215686 0.82352941 0.61960784",
    "ANSIBrightBlueColor": "0.10588235 0.73725490 0.86666667",
    "ANSIBrightMagentaColor": "0.73333333 0.89019608 0.93333333",
    "ANSIBrightCyanColor": "0.52549020 0.67058824 0.70196078",
    "ANSIBrightWhiteColor": "0.99607843 0.89019608 0.80392157",
    "BackgroundColor": "0.03137255 0.07450980 0.10196078",
    "TextColor": "0.71764706 0.61176471 0.49411765",
    "TextBoldColor": "0.71764706 0.61176471 0.49411765",
    "CursorColor": "0.71764706 0.61176471 0.49411765",
    "SelectionColor": "0.25882353 0.29411765 0.32156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sea Shells"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sea Shells.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
