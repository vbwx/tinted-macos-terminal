#!/usr/bin/python3
# OneDark for macOS Terminal
# License: MIT
# Scheme author: Lalit Magant (http://github.com/tilal6991)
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
    "ANSIBlackColor": "0.20784314 0.23137255 0.27058824",
    "ANSIRedColor": "0.87843137 0.42352941 0.45882353",
    "ANSIGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIYellowColor": "0.89803922 0.75294118 0.48235294",
    "ANSIBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIMagentaColor": "0.77647059 0.47058824 0.86666667",
    "ANSICyanColor": "0.33725490 0.71372549 0.76078431",
    "ANSIWhiteColor": "0.71372549 0.74117647 0.79215686",
    "ANSIBrightBlackColor": "0.32941176 0.34509804 0.38431373",
    "ANSIBrightRedColor": "0.87843137 0.42352941 0.45882353",
    "ANSIBrightGreenColor": "0.59607843 0.76470588 0.47450980",
    "ANSIBrightYellowColor": "0.89803922 0.75294118 0.48235294",
    "ANSIBrightBlueColor": "0.38039216 0.68627451 0.93725490",
    "ANSIBrightMagentaColor": "0.77647059 0.47058824 0.86666667",
    "ANSIBrightCyanColor": "0.33725490 0.71372549 0.76078431",
    "ANSIBrightWhiteColor": "0.78431373 0.80000000 0.83137255",
    "BackgroundColor": "0.15686275 0.17254902 0.20392157",
    "TextColor": "0.67058824 0.69803922 0.74901961",
    "TextBoldColor": "0.67058824 0.69803922 0.74901961",
    "CursorColor": "0.67058824 0.69803922 0.74901961",
    "SelectionColor": "0.24313725 0.26666667 0.31764706"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "OneDark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "OneDark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
