#!/usr/bin/python3
# Katy for macOS Terminal
# License: MIT
# Scheme author: George Essig (https://github.com/gessig)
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
    "ANSIBlackColor": "0.26666667 0.25882353 0.40392157",
    "ANSIRedColor": "0.43137255 0.59607843 0.88235294",
    "ANSIGreenColor": "0.47058824 0.75294118 0.43137255",
    "ANSIYellowColor": "0.87843137 0.64705882 0.34117647",
    "ANSIBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIMagentaColor": "0.78039216 0.57254902 0.91764706",
    "ANSICyanColor": "0.51372549 0.71764706 0.89803922",
    "ANSIWhiteColor": "0.58431373 0.61568627 0.79607843",
    "ANSIBrightBlackColor": "0.40392157 0.43137255 0.58431373",
    "ANSIBrightRedColor": "0.43137255 0.59607843 0.88235294",
    "ANSIBrightGreenColor": "0.47058824 0.75294118 0.43137255",
    "ANSIBrightYellowColor": "0.87843137 0.64705882 0.34117647",
    "ANSIBrightBlueColor": "0.50980392 0.66666667 1.00000000",
    "ANSIBrightMagentaColor": "0.78039216 0.57254902 0.91764706",
    "ANSIBrightCyanColor": "0.51372549 0.71764706 0.89803922",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16078431 0.17647059 0.24313725",
    "TextColor": "0.58431373 0.61568627 0.79607843",
    "TextBoldColor": "0.58431373 0.61568627 0.79607843",
    "CursorColor": "0.58431373 0.61568627 0.79607843",
    "SelectionColor": "0.36078431 0.34901961 0.54509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Katy"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Katy.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
