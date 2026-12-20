#!/usr/bin/python3
# Paris for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.16078431 0.10196078 0.24313725",
    "ANSIRedColor": "0.98823529 0.38039216 0.55294118",
    "ANSIGreenColor": "0.48235294 0.84705882 0.56078431",
    "ANSIYellowColor": "0.98823529 0.89803922 0.40000000",
    "ANSIBlueColor": "0.63921569 0.95294118 1.00000000",
    "ANSIMagentaColor": "0.76862745 0.74117647 1.00000000",
    "ANSICyanColor": "0.63921569 0.95294118 1.00000000",
    "ANSIWhiteColor": "0.97647059 0.95686275 1.00000000",
    "ANSIBrightBlackColor": "0.76862745 0.74117647 1.00000000",
    "ANSIBrightRedColor": "0.98823529 0.38039216 0.55294118",
    "ANSIBrightGreenColor": "0.48235294 0.84705882 0.56078431",
    "ANSIBrightYellowColor": "0.98823529 0.89803922 0.40000000",
    "ANSIBrightBlueColor": "0.63921569 0.95294118 1.00000000",
    "ANSIBrightMagentaColor": "0.76862745 0.74117647 1.00000000",
    "ANSIBrightCyanColor": "0.63921569 0.95294118 1.00000000",
    "ANSIBrightWhiteColor": "0.96862745 0.94509804 1.00000000",
    "BackgroundColor": "0.10196078 0.03921569 0.18823529",
    "TextColor": "0.96862745 0.94509804 1.00000000",
    "TextBoldColor": "0.96862745 0.94509804 1.00000000",
    "CursorColor": "0.96862745 0.94509804 1.00000000",
    "SelectionColor": "0.20784314 0.14901961 0.28627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Paris"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Paris.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
