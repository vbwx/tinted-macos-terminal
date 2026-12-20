#!/usr/bin/python3
# Default Dark for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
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
    "ANSIBlackColor": "0.15686275 0.15686275 0.15686275",
    "ANSIRedColor": "0.67058824 0.27450980 0.25882353",
    "ANSIGreenColor": "0.63137255 0.70980392 0.42352941",
    "ANSIYellowColor": "0.96862745 0.79215686 0.53333333",
    "ANSIBlueColor": "0.48627451 0.68627451 0.76078431",
    "ANSIMagentaColor": "0.72941176 0.54509804 0.68627451",
    "ANSICyanColor": "0.52549020 0.75686275 0.72549020",
    "ANSIWhiteColor": "0.90980392 0.90980392 0.90980392",
    "ANSIBrightBlackColor": "0.34509804 0.34509804 0.34509804",
    "ANSIBrightRedColor": "0.67058824 0.27450980 0.25882353",
    "ANSIBrightGreenColor": "0.63137255 0.70980392 0.42352941",
    "ANSIBrightYellowColor": "0.96862745 0.79215686 0.53333333",
    "ANSIBrightBlueColor": "0.48627451 0.68627451 0.76078431",
    "ANSIBrightMagentaColor": "0.72941176 0.54509804 0.68627451",
    "ANSIBrightCyanColor": "0.52549020 0.75686275 0.72549020",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.09411765 0.09411765 0.09411765",
    "TextColor": "0.84705882 0.84705882 0.84705882",
    "TextBoldColor": "0.84705882 0.84705882 0.84705882",
    "CursorColor": "0.84705882 0.84705882 0.84705882",
    "SelectionColor": "0.21960784 0.21960784 0.21960784"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Default Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Default Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
