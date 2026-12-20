#!/usr/bin/python3
# Nord for macOS Terminal
# License: MIT
# Scheme author: arcticicestudio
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
    "ANSIBlackColor": "0.23137255 0.25882353 0.32156863",
    "ANSIRedColor": "0.74901961 0.38039216 0.41568627",
    "ANSIGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIYellowColor": "0.92156863 0.79607843 0.54509804",
    "ANSIBlueColor": "0.50588235 0.63137255 0.75686275",
    "ANSIMagentaColor": "0.70588235 0.55686275 0.67843137",
    "ANSICyanColor": "0.53333333 0.75294118 0.81568627",
    "ANSIWhiteColor": "0.92549020 0.93725490 0.95686275",
    "ANSIBrightBlackColor": "0.29803922 0.33725490 0.41568627",
    "ANSIBrightRedColor": "0.74901961 0.38039216 0.41568627",
    "ANSIBrightGreenColor": "0.63921569 0.74509804 0.54901961",
    "ANSIBrightYellowColor": "0.92156863 0.79607843 0.54509804",
    "ANSIBrightBlueColor": "0.50588235 0.63137255 0.75686275",
    "ANSIBrightMagentaColor": "0.70588235 0.55686275 0.67843137",
    "ANSIBrightCyanColor": "0.53333333 0.75294118 0.81568627",
    "ANSIBrightWhiteColor": "0.56078431 0.73725490 0.73333333",
    "BackgroundColor": "0.18039216 0.20392157 0.25098039",
    "TextColor": "0.89803922 0.91372549 0.94117647",
    "TextBoldColor": "0.89803922 0.91372549 0.94117647",
    "CursorColor": "0.89803922 0.91372549 0.94117647",
    "SelectionColor": "0.26274510 0.29803922 0.36862745"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nord"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nord.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
