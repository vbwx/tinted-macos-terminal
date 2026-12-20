#!/usr/bin/python3
# OneDark Dark for macOS Terminal
# License: MIT
# Scheme author: olimorris (https://github.com/olimorris)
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
    "ANSIBlackColor": "0.10980392 0.12156863 0.14117647",
    "ANSIRedColor": "0.93725490 0.34901961 0.43529412",
    "ANSIGreenColor": "0.53725490 0.79215686 0.47058824",
    "ANSIYellowColor": "0.89803922 0.75294118 0.48235294",
    "ANSIBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIMagentaColor": "0.83529412 0.37254902 0.87058824",
    "ANSICyanColor": "0.16862745 0.72941176 0.77254902",
    "ANSIWhiteColor": "0.71372549 0.74117647 0.79215686",
    "ANSIBrightBlackColor": "0.26274510 0.28235294 0.32156863",
    "ANSIBrightRedColor": "0.93725490 0.34901961 0.43529412",
    "ANSIBrightGreenColor": "0.53725490 0.79215686 0.47058824",
    "ANSIBrightYellowColor": "0.89803922 0.75294118 0.48235294",
    "ANSIBrightBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIBrightMagentaColor": "0.83529412 0.37254902 0.87058824",
    "ANSIBrightCyanColor": "0.16862745 0.72941176 0.77254902",
    "ANSIBrightWhiteColor": "0.78431373 0.80000000 0.83137255",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.67058824 0.69803922 0.74901961",
    "TextBoldColor": "0.67058824 0.69803922 0.74901961",
    "CursorColor": "0.67058824 0.69803922 0.74901961",
    "SelectionColor": "0.17254902 0.19215686 0.22745098"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "OneDark Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "OneDark Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
