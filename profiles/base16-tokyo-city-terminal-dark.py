#!/usr/bin/python3
# Tokyo City Terminal Dark for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball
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
    "ANSIBlackColor": "0.11372549 0.14509804 0.17254902",
    "ANSIRedColor": "0.85098039 0.32941176 0.40784314",
    "ANSIGreenColor": "0.54509804 0.83137255 0.61176471",
    "ANSIYellowColor": "0.92156863 0.74901961 0.51372549",
    "ANSIBlueColor": "0.32549020 0.60392157 0.98823529",
    "ANSIMagentaColor": "0.71372549 0.17647059 0.39607843",
    "ANSICyanColor": "0.43921569 0.88235294 0.90980392",
    "ANSIWhiteColor": "0.96470588 0.96470588 0.97254902",
    "ANSIBrightBlackColor": "0.32156863 0.38431373 0.43921569",
    "ANSIBrightRedColor": "0.85098039 0.32941176 0.40784314",
    "ANSIBrightGreenColor": "0.54509804 0.83137255 0.61176471",
    "ANSIBrightYellowColor": "0.92156863 0.74901961 0.51372549",
    "ANSIBrightBlueColor": "0.32549020 0.60392157 0.98823529",
    "ANSIBrightMagentaColor": "0.71372549 0.17647059 0.39607843",
    "ANSIBrightCyanColor": "0.43921569 0.88235294 0.90980392",
    "ANSIBrightWhiteColor": "0.98431373 0.98431373 0.99215686",
    "BackgroundColor": "0.09019608 0.11372549 0.13725490",
    "TextColor": "0.84705882 0.88627451 0.92549020",
    "TextBoldColor": "0.84705882 0.88627451 0.92549020",
    "CursorColor": "0.84705882 0.88627451 0.92549020",
    "SelectionColor": "0.15686275 0.19607843 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyo City Terminal Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyo City Terminal Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
