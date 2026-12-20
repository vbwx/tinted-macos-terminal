#!/usr/bin/python3
# Ocote for macOS Terminal
# License: MIT
# Scheme author: Teshre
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
    "ANSIBlackColor": "0.12941176 0.10588235 0.07450980",
    "ANSIRedColor": "0.90980392 0.38823529 0.35294118",
    "ANSIGreenColor": "0.49019608 0.78823529 0.47843137",
    "ANSIYellowColor": "0.90980392 0.70588235 0.22745098",
    "ANSIBlueColor": "0.50980392 0.65098039 0.87843137",
    "ANSIMagentaColor": "0.77254902 0.54117647 0.87843137",
    "ANSICyanColor": "0.42745098 0.84705882 0.78431373",
    "ANSIWhiteColor": "0.94509804 0.91372549 0.85098039",
    "ANSIBrightBlackColor": "0.41960784 0.38431373 0.32549020",
    "ANSIBrightRedColor": "0.90980392 0.38823529 0.35294118",
    "ANSIBrightGreenColor": "0.49019608 0.78823529 0.47843137",
    "ANSIBrightYellowColor": "0.90980392 0.70588235 0.22745098",
    "ANSIBrightBlueColor": "0.50980392 0.65098039 0.87843137",
    "ANSIBrightMagentaColor": "0.77254902 0.54117647 0.87843137",
    "ANSIBrightCyanColor": "0.42745098 0.84705882 0.78431373",
    "ANSIBrightWhiteColor": "0.98039216 0.96470588 0.92549020",
    "BackgroundColor": "0.07843137 0.06274510 0.04705882",
    "TextColor": "0.90588235 0.86274510 0.77647059",
    "TextBoldColor": "0.90588235 0.86274510 0.77647059",
    "CursorColor": "0.90588235 0.86274510 0.77647059",
    "SelectionColor": "0.22745098 0.18039216 0.10980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Ocote"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Ocote.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
