#!/usr/bin/python3
# Noche for macOS Terminal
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
    "ANSIBlackColor": "0.09411765 0.10980392 0.17254902",
    "ANSIRedColor": "0.88627451 0.44705882 0.49411765",
    "ANSIGreenColor": "0.48627451 0.77254902 0.58823529",
    "ANSIYellowColor": "0.84705882 0.75294118 0.38431373",
    "ANSIBlueColor": "0.47843137 0.62745098 0.90980392",
    "ANSIMagentaColor": "0.71764706 0.60392157 0.87843137",
    "ANSICyanColor": "0.42745098 0.84705882 0.81568627",
    "ANSIWhiteColor": "0.85098039 0.87843137 0.95294118",
    "ANSIBrightBlackColor": "0.35294118 0.38039216 0.47058824",
    "ANSIBrightRedColor": "0.88627451 0.44705882 0.49411765",
    "ANSIBrightGreenColor": "0.48627451 0.77254902 0.58823529",
    "ANSIBrightYellowColor": "0.84705882 0.75294118 0.38431373",
    "ANSIBrightBlueColor": "0.47843137 0.62745098 0.90980392",
    "ANSIBrightMagentaColor": "0.71764706 0.60392157 0.87843137",
    "ANSIBrightCyanColor": "0.42745098 0.84705882 0.81568627",
    "ANSIBrightWhiteColor": "0.90196078 0.92549020 0.98039216",
    "BackgroundColor": "0.04705882 0.05490196 0.08627451",
    "TextColor": "0.79607843 0.83137255 0.92549020",
    "TextBoldColor": "0.79607843 0.83137255 0.92549020",
    "CursorColor": "0.79607843 0.83137255 0.92549020",
    "SelectionColor": "0.13725490 0.16470588 0.25098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Noche"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Noche.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
