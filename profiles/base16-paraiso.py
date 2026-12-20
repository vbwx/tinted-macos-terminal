#!/usr/bin/python3
# Paraiso for macOS Terminal
# License: MIT
# Scheme author: Jan T. Sott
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
    "ANSIBlackColor": "0.25490196 0.19607843 0.24705882",
    "ANSIRedColor": "0.93725490 0.38039216 0.33333333",
    "ANSIGreenColor": "0.28235294 0.71372549 0.52156863",
    "ANSIYellowColor": "0.99607843 0.76862745 0.09411765",
    "ANSIBlueColor": "0.02352941 0.71372549 0.93725490",
    "ANSIMagentaColor": "0.50588235 0.35686275 0.64313725",
    "ANSICyanColor": "0.35686275 0.76862745 0.74901961",
    "ANSIWhiteColor": "0.72549020 0.71372549 0.69019608",
    "ANSIBrightBlackColor": "0.46666667 0.43137255 0.44313725",
    "ANSIBrightRedColor": "0.93725490 0.38039216 0.33333333",
    "ANSIBrightGreenColor": "0.28235294 0.71372549 0.52156863",
    "ANSIBrightYellowColor": "0.99607843 0.76862745 0.09411765",
    "ANSIBrightBlueColor": "0.02352941 0.71372549 0.93725490",
    "ANSIBrightMagentaColor": "0.50588235 0.35686275 0.64313725",
    "ANSIBrightCyanColor": "0.35686275 0.76862745 0.74901961",
    "ANSIBrightWhiteColor": "0.90588235 0.91372549 0.85882353",
    "BackgroundColor": "0.18431373 0.11764706 0.18039216",
    "TextColor": "0.63921569 0.61960784 0.60784314",
    "TextBoldColor": "0.63921569 0.61960784 0.60784314",
    "CursorColor": "0.63921569 0.61960784 0.60784314",
    "SelectionColor": "0.30980392 0.25882353 0.29803922"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Paraiso"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Paraiso.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
