#!/usr/bin/python3
# One Light for macOS Terminal
# License: MIT
# Scheme author: Daniel Pfeifer (http://github.com/purpleKarrot)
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
    "ANSIBlackColor": "0.94117647 0.94117647 0.94509804",
    "ANSIRedColor": "0.79215686 0.07058824 0.26274510",
    "ANSIGreenColor": "0.31372549 0.63137255 0.30980392",
    "ANSIYellowColor": "0.75686275 0.51764706 0.00392157",
    "ANSIBlueColor": "0.25098039 0.47058824 0.94901961",
    "ANSIMagentaColor": "0.65098039 0.14901961 0.64313725",
    "ANSICyanColor": "0.00392157 0.51764706 0.73725490",
    "ANSIWhiteColor": "0.12549020 0.13333333 0.15294118",
    "ANSIBrightBlackColor": "0.62745098 0.63137255 0.65490196",
    "ANSIBrightRedColor": "0.79215686 0.07058824 0.26274510",
    "ANSIBrightGreenColor": "0.31372549 0.63137255 0.30980392",
    "ANSIBrightYellowColor": "0.75686275 0.51764706 0.00392157",
    "ANSIBrightBlueColor": "0.25098039 0.47058824 0.94901961",
    "ANSIBrightMagentaColor": "0.65098039 0.14901961 0.64313725",
    "ANSIBrightCyanColor": "0.00392157 0.51764706 0.73725490",
    "ANSIBrightWhiteColor": "0.03529412 0.03921569 0.04313725",
    "BackgroundColor": "0.98039216 0.98039216 0.98039216",
    "TextColor": "0.21960784 0.22745098 0.25882353",
    "TextBoldColor": "0.21960784 0.22745098 0.25882353",
    "CursorColor": "0.21960784 0.22745098 0.25882353",
    "SelectionColor": "0.89803922 0.89803922 0.90196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "One Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "One Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
