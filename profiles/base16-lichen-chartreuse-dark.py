#!/usr/bin/python3
# Lichen Chartreuse Dark for macOS Terminal
# License: MIT
# Scheme author: Aaron Colichia (https://aaron.colichia.org/)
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
    "ANSIBlackColor": "0.10980392 0.11764706 0.10196078",
    "ANSIRedColor": "0.88627451 0.54509804 0.50980392",
    "ANSIGreenColor": "0.51372549 0.74117647 0.64705882",
    "ANSIYellowColor": "0.69803922 0.81568627 0.51764706",
    "ANSIBlueColor": "0.47058824 0.67843137 0.76862745",
    "ANSIMagentaColor": "0.74901961 0.65098039 0.83137255",
    "ANSICyanColor": "0.61176471 0.77647059 0.78823529",
    "ANSIWhiteColor": "0.92549020 0.93725490 0.90588235",
    "ANSIBrightBlackColor": "0.53725490 0.57254902 0.50980392",
    "ANSIBrightRedColor": "0.88627451 0.54509804 0.50980392",
    "ANSIBrightGreenColor": "0.51372549 0.74117647 0.64705882",
    "ANSIBrightYellowColor": "0.69803922 0.81568627 0.51764706",
    "ANSIBrightBlueColor": "0.47058824 0.67843137 0.76862745",
    "ANSIBrightMagentaColor": "0.74901961 0.65098039 0.83137255",
    "ANSIBrightCyanColor": "0.61176471 0.77647059 0.78823529",
    "ANSIBrightWhiteColor": "0.98823529 0.98823529 0.98039216",
    "BackgroundColor": "0.08235294 0.08627451 0.07450980",
    "TextColor": "0.87843137 0.89803922 0.85490196",
    "TextBoldColor": "0.87843137 0.89803922 0.85490196",
    "CursorColor": "0.87843137 0.89803922 0.85490196",
    "SelectionColor": "0.24313725 0.31764706 0.13725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lichen Chartreuse Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lichen Chartreuse Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
