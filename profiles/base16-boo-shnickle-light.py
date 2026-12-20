#!/usr/bin/python3
# boo-shnickle-light for macOS Terminal
# License: MIT
# Scheme author: boo-shnickle (@boo_shnickle)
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
    "ANSIBlackColor": "0.87058824 0.87058824 0.69803922",
    "ANSIRedColor": "1.00000000 0.74901961 0.64705882",
    "ANSIGreenColor": "0.90588235 1.00000000 0.60000000",
    "ANSIYellowColor": "1.00000000 0.94901961 0.60000000",
    "ANSIBlueColor": "0.74901961 0.74901961 0.85098039",
    "ANSIMagentaColor": "0.94901961 0.74901961 0.85098039",
    "ANSICyanColor": "0.74901961 1.00000000 0.77254902",
    "ANSIWhiteColor": "0.22745098 0.22745098 0.18039216",
    "ANSIBrightBlackColor": "0.61176471 0.61176471 0.49019608",
    "ANSIBrightRedColor": "1.00000000 0.74901961 0.64705882",
    "ANSIBrightGreenColor": "0.90588235 1.00000000 0.60000000",
    "ANSIBrightYellowColor": "1.00000000 0.94901961 0.60000000",
    "ANSIBrightBlueColor": "0.74901961 0.74901961 0.85098039",
    "ANSIBrightMagentaColor": "0.94901961 0.74901961 0.85098039",
    "ANSIBrightCyanColor": "0.74901961 1.00000000 0.77254902",
    "ANSIBrightWhiteColor": "0.09803922 0.09803922 0.07843137",
    "BackgroundColor": "1.00000000 1.00000000 0.80000000",
    "TextColor": "0.35686275 0.35686275 0.28627451",
    "TextBoldColor": "0.35686275 0.35686275 0.28627451",
    "CursorColor": "0.35686275 0.35686275 0.28627451",
    "SelectionColor": "0.74117647 0.74117647 0.59215686"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "boo-shnickle-light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "boo-shnickle-light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
