#!/usr/bin/python3
# Tokyodark Terminal for macOS Terminal
# License: MIT
# Scheme author: Tiagovla (https://github.com/tiagovla/)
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
    "ANSIBlackColor": "0.10196078 0.10588235 0.16470588",
    "ANSIRedColor": "0.93333333 0.42745098 0.52156863",
    "ANSIGreenColor": "0.58431373 0.77254902 0.38039216",
    "ANSIYellowColor": "0.84313725 0.65098039 0.37254902",
    "ANSIBlueColor": "0.44313725 0.60000000 0.93333333",
    "ANSIMagentaColor": "0.64313725 0.52156863 0.86666667",
    "ANSICyanColor": "0.21960784 0.65882353 0.61568627",
    "ANSIWhiteColor": "0.62745098 0.65882353 0.80392157",
    "ANSIBrightBlackColor": "0.15686275 0.17254902 0.20392157",
    "ANSIBrightRedColor": "0.93333333 0.42745098 0.52156863",
    "ANSIBrightGreenColor": "0.58431373 0.77254902 0.38039216",
    "ANSIBrightYellowColor": "0.84313725 0.65098039 0.37254902",
    "ANSIBrightBlueColor": "0.44313725 0.60000000 0.93333333",
    "ANSIBrightMagentaColor": "0.64313725 0.52156863 0.86666667",
    "ANSIBrightCyanColor": "0.21960784 0.65882353 0.61568627",
    "ANSIBrightWhiteColor": "0.62745098 0.65882353 0.80392157",
    "BackgroundColor": "0.06666667 0.07058824 0.11372549",
    "TextColor": "0.62745098 0.65882353 0.80392157",
    "TextBoldColor": "0.62745098 0.65882353 0.80392157",
    "CursorColor": "0.62745098 0.65882353 0.80392157",
    "SelectionColor": "0.12941176 0.13333333 0.20392157"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyodark Terminal"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyodark Terminal.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
