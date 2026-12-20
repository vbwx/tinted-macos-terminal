#!/usr/bin/python3
# ShadeSmear Light for macOS Terminal
# License: MIT
# Scheme author: Kyle Giammarco (http://kyle.giammar.co)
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
    "ANSIBlackColor": "0.89411765 0.89411765 0.89411765",
    "ANSIRedColor": "0.80000000 0.32941176 0.31372549",
    "ANSIGreenColor": "0.44313725 0.59607843 0.23137255",
    "ANSIYellowColor": "0.18823529 0.47058824 0.47058824",
    "ANSIBlueColor": "0.21568627 0.38823529 0.53333333",
    "ANSIMagentaColor": "0.84313725 0.67058824 0.32941176",
    "ANSICyanColor": "0.77254902 0.49019608 0.25882353",
    "ANSIWhiteColor": "0.10980392 0.10980392 0.10980392",
    "ANSIBrightBlackColor": "0.30588235 0.30588235 0.30588235",
    "ANSIBrightRedColor": "0.80000000 0.32941176 0.31372549",
    "ANSIBrightGreenColor": "0.44313725 0.59607843 0.23137255",
    "ANSIBrightYellowColor": "0.18823529 0.47058824 0.47058824",
    "ANSIBrightBlueColor": "0.21568627 0.38823529 0.53333333",
    "ANSIBrightMagentaColor": "0.84313725 0.67058824 0.32941176",
    "ANSIBrightCyanColor": "0.77254902 0.49019608 0.25882353",
    "ANSIBrightWhiteColor": "0.89411765 0.89411765 0.89411765",
    "BackgroundColor": "0.85882353 0.85882353 0.85882353",
    "TextColor": "0.13725490 0.13725490 0.13725490",
    "TextBoldColor": "0.13725490 0.13725490 0.13725490",
    "CursorColor": "0.13725490 0.13725490 0.13725490",
    "SelectionColor": "0.75294118 0.75294118 0.75294118"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "ShadeSmear Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "ShadeSmear Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
