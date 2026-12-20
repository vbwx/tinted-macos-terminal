#!/usr/bin/python3
# iA Dark for macOS Terminal
# License: MIT
# Scheme author: iA Inc. (modified by aramisgithub)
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
    "ANSIBlackColor": "0.13333333 0.13333333 0.13333333",
    "ANSIRedColor": "0.84705882 0.52156863 0.40784314",
    "ANSIGreenColor": "0.51372549 0.64313725 0.44313725",
    "ANSIYellowColor": "0.72549020 0.57647059 0.32549020",
    "ANSIBlueColor": "0.55686275 0.80000000 0.86666667",
    "ANSIMagentaColor": "0.72549020 0.55686275 0.69803922",
    "ANSICyanColor": "0.48627451 0.61176471 0.68235294",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.46274510 0.46274510 0.46274510",
    "ANSIBrightRedColor": "0.84705882 0.52156863 0.40784314",
    "ANSIBrightGreenColor": "0.51372549 0.64313725 0.44313725",
    "ANSIBrightYellowColor": "0.72549020 0.57647059 0.32549020",
    "ANSIBrightBlueColor": "0.55686275 0.80000000 0.86666667",
    "ANSIBrightMagentaColor": "0.72549020 0.55686275 0.69803922",
    "ANSIBrightCyanColor": "0.48627451 0.61176471 0.68235294",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.10196078 0.10196078 0.10196078",
    "TextColor": "0.80000000 0.80000000 0.80000000",
    "TextBoldColor": "0.80000000 0.80000000 0.80000000",
    "CursorColor": "0.80000000 0.80000000 0.80000000",
    "SelectionColor": "0.11372549 0.25490196 0.30196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "iA Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "iA Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
