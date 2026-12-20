#!/usr/bin/python3
# Smyck for macOS Terminal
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
    "ANSIRedColor": "0.71764706 0.25490196 0.19215686",
    "ANSIGreenColor": "0.49019608 0.66274510 0.00000000",
    "ANSIYellowColor": "0.55294118 0.81176471 0.94117647",
    "ANSIBlueColor": "0.38431373 0.63921569 0.76862745",
    "ANSIMagentaColor": "0.72549020 0.54117647 0.80000000",
    "ANSICyanColor": "0.12549020 0.45098039 0.51372549",
    "ANSIWhiteColor": "0.62745098 0.62745098 0.62745098",
    "ANSIBrightBlackColor": "0.51372549 0.51372549 0.51372549",
    "ANSIBrightRedColor": "0.83921569 0.51372549 0.48235294",
    "ANSIBrightGreenColor": "0.76862745 0.94117647 0.21176471",
    "ANSIBrightYellowColor": "0.99607843 0.88235294 0.30196078",
    "ANSIBrightBlueColor": "0.55294118 0.81176471 0.94117647",
    "ANSIBrightMagentaColor": "0.96862745 0.60000000 1.00000000",
    "ANSIBrightCyanColor": "0.41176471 0.85098039 0.81176471",
    "ANSIBrightWhiteColor": "0.96862745 0.96862745 0.96862745",
    "BackgroundColor": "0.10588235 0.10588235 0.10588235",
    "TextColor": "0.58823529 0.58823529 0.58823529",
    "TextBoldColor": "0.58823529 0.58823529 0.58823529",
    "CursorColor": "0.58823529 0.58823529 0.58823529",
    "SelectionColor": "0.47843137 0.47843137 0.47843137"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Smyck"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Smyck.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
