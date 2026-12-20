#!/usr/bin/python3
# Purple Rain for macOS Terminal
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
    "ANSIRedColor": "1.00000000 0.14901961 0.05098039",
    "ANSIGreenColor": "0.60392157 0.88627451 0.01568627",
    "ANSIYellowColor": "0.00000000 0.64705882 1.00000000",
    "ANSIBlueColor": "0.00000000 0.63137255 0.97647059",
    "ANSIMagentaColor": "0.50196078 0.35686275 0.70980392",
    "ANSICyanColor": "0.00000000 0.86666667 0.93725490",
    "ANSIWhiteColor": "0.99607843 1.00000000 1.00000000",
    "ANSIBrightBlackColor": "0.49803922 0.49803922 0.49803922",
    "ANSIBrightRedColor": "1.00000000 0.25882353 0.31372549",
    "ANSIBrightGreenColor": "0.72156863 0.89019608 0.42745098",
    "ANSIBrightYellowColor": "1.00000000 0.84705882 0.32156863",
    "ANSIBrightBlueColor": "0.00000000 0.64705882 1.00000000",
    "ANSIBrightMagentaColor": "0.67058824 0.47843137 0.93725490",
    "ANSIBrightCyanColor": "0.45490196 0.98823529 0.95294118",
    "ANSIBrightWhiteColor": "0.99607843 1.00000000 1.00000000",
    "BackgroundColor": "0.12549020 0.03137255 0.29019608",
    "TextColor": "0.82745098 0.83137255 0.83137255",
    "TextBoldColor": "0.82745098 0.83137255 0.83137255",
    "CursorColor": "0.82745098 0.83137255 0.83137255",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Purple Rain"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Purple Rain.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
