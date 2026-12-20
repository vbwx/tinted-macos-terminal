#!/usr/bin/python3
# Sandcastle for macOS Terminal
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
    "ANSIBlackColor": "0.17254902 0.19607843 0.23137255",
    "ANSIRedColor": "0.51372549 0.64705882 0.59607843",
    "ANSIGreenColor": "0.32156863 0.54509804 0.54509804",
    "ANSIYellowColor": "0.62745098 0.49411765 0.23137255",
    "ANSIBlueColor": "0.51372549 0.64705882 0.59607843",
    "ANSIMagentaColor": "0.84313725 0.37254902 0.37254902",
    "ANSICyanColor": "0.51372549 0.64705882 0.59607843",
    "ANSIWhiteColor": "0.83529412 0.76862745 0.63137255",
    "ANSIBrightBlackColor": "0.40000000 0.36078431 0.32941176",
    "ANSIBrightRedColor": "0.51372549 0.64705882 0.59607843",
    "ANSIBrightGreenColor": "0.32156863 0.54509804 0.54509804",
    "ANSIBrightYellowColor": "0.62745098 0.49411765 0.23137255",
    "ANSIBrightBlueColor": "0.51372549 0.64705882 0.59607843",
    "ANSIBrightMagentaColor": "0.84313725 0.37254902 0.37254902",
    "ANSIBrightCyanColor": "0.51372549 0.64705882 0.59607843",
    "ANSIBrightWhiteColor": "0.99215686 0.95686275 0.75686275",
    "BackgroundColor": "0.15686275 0.17254902 0.20392157",
    "TextColor": "0.65882353 0.60000000 0.51764706",
    "TextBoldColor": "0.65882353 0.60000000 0.51764706",
    "CursorColor": "0.65882353 0.60000000 0.51764706",
    "SelectionColor": "0.24313725 0.26666667 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sandcastle"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sandcastle.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
