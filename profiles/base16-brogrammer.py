#!/usr/bin/python3
# Brogrammer for macOS Terminal
# License: MIT
# Scheme author: Vik Ramanujam (http://github.com/piggyslasher)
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
    "ANSIBlackColor": "0.97254902 0.06666667 0.09411765",
    "ANSIRedColor": "0.83921569 0.85882353 0.89803922",
    "ANSIGreenColor": "0.95294118 0.74117647 0.03529412",
    "ANSIYellowColor": "0.11372549 0.82745098 0.38039216",
    "ANSIBlueColor": "0.32549020 0.31372549 0.72549020",
    "ANSIMagentaColor": "0.05882353 0.49019608 0.85882353",
    "ANSICyanColor": "0.06274510 0.50588235 0.83921569",
    "ANSIWhiteColor": "0.06274510 0.50588235 0.83921569",
    "ANSIBrightBlackColor": "0.92549020 0.72941176 0.05882353",
    "ANSIBrightRedColor": "0.83921569 0.85882353 0.89803922",
    "ANSIBrightGreenColor": "0.95294118 0.74117647 0.03529412",
    "ANSIBrightYellowColor": "0.11372549 0.82745098 0.38039216",
    "ANSIBrightBlueColor": "0.32549020 0.31372549 0.72549020",
    "ANSIBrightMagentaColor": "0.05882353 0.49019608 0.85882353",
    "ANSIBrightCyanColor": "0.06274510 0.50588235 0.83921569",
    "ANSIBrightWhiteColor": "0.83921569 0.85882353 0.89803922",
    "BackgroundColor": "0.12156863 0.12156863 0.12156863",
    "TextColor": "0.30588235 0.35294118 0.71764706",
    "TextBoldColor": "0.30588235 0.35294118 0.71764706",
    "CursorColor": "0.30588235 0.35294118 0.71764706",
    "SelectionColor": "0.17647059 0.77254902 0.36862745"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Brogrammer"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Brogrammer.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
