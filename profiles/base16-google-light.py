#!/usr/bin/python3
# Google Light for macOS Terminal
# License: MIT
# Scheme author: Seth Wright (http://sethawright.com)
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
    "ANSIBlackColor": "0.87843137 0.87843137 0.87843137",
    "ANSIRedColor": "0.80000000 0.20392157 0.16862745",
    "ANSIGreenColor": "0.09803922 0.53333333 0.26666667",
    "ANSIYellowColor": "0.98431373 0.66274510 0.13333333",
    "ANSIBlueColor": "0.22352941 0.44313725 0.92941176",
    "ANSIMagentaColor": "0.63921569 0.41568627 0.78039216",
    "ANSICyanColor": "0.22352941 0.44313725 0.92941176",
    "ANSIWhiteColor": "0.15686275 0.16470588 0.18039216",
    "ANSIBrightBlackColor": "0.70588235 0.71764706 0.70588235",
    "ANSIBrightRedColor": "0.80000000 0.20392157 0.16862745",
    "ANSIBrightGreenColor": "0.09803922 0.53333333 0.26666667",
    "ANSIBrightYellowColor": "0.98431373 0.66274510 0.13333333",
    "ANSIBrightBlueColor": "0.22352941 0.44313725 0.92941176",
    "ANSIBrightMagentaColor": "0.63921569 0.41568627 0.78039216",
    "ANSIBrightCyanColor": "0.22352941 0.44313725 0.92941176",
    "ANSIBrightWhiteColor": "0.11372549 0.12156863 0.12941176",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.21568627 0.23137255 0.25490196",
    "TextBoldColor": "0.21568627 0.23137255 0.25490196",
    "CursorColor": "0.21568627 0.23137255 0.25490196",
    "SelectionColor": "0.77254902 0.78431373 0.77647059"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Google Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Google Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
