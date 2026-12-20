#!/usr/bin/python3
# Dark Violet for macOS Terminal
# License: MIT
# Scheme author: ruler501 (https://github.com/ruler501/base16-darkviolet)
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
    "ANSIBlackColor": "0.13725490 0.10196078 0.25098039",
    "ANSIRedColor": "0.65882353 0.18039216 0.90196078",
    "ANSIGreenColor": "0.27058824 0.58431373 0.90196078",
    "ANSIYellowColor": "0.94901961 0.61568627 0.94901961",
    "ANSIBlueColor": "0.25490196 0.21176471 0.85098039",
    "ANSIMagentaColor": "0.49411765 0.36078431 0.90196078",
    "ANSICyanColor": "0.25098039 0.87450980 1.00000000",
    "ANSIWhiteColor": "0.56470588 0.27058824 0.90196078",
    "ANSIBrightBlackColor": "0.34901961 0.20000000 0.50196078",
    "ANSIBrightRedColor": "0.65882353 0.18039216 0.90196078",
    "ANSIBrightGreenColor": "0.27058824 0.58431373 0.90196078",
    "ANSIBrightYellowColor": "0.94901961 0.61568627 0.94901961",
    "ANSIBrightBlueColor": "0.25490196 0.21176471 0.85098039",
    "ANSIBrightMagentaColor": "0.49411765 0.36078431 0.90196078",
    "ANSIBrightCyanColor": "0.25098039 0.87450980 1.00000000",
    "ANSIBrightWhiteColor": "0.63921569 0.40000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.69019608 0.54117647 0.90196078",
    "TextBoldColor": "0.69019608 0.54117647 0.90196078",
    "CursorColor": "0.69019608 0.54117647 0.90196078",
    "SelectionColor": "0.26274510 0.17647059 0.34901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Dark Violet"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Dark Violet.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
