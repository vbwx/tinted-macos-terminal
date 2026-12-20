#!/usr/bin/python3
# Mountain for macOS Terminal
# License: MIT
# Scheme author: Stefan Weigl-Bosker (https://github.com/sweiglbosker), based on Mountain Theme (https://github.com/mountain-theme/Mountain)
# Scheme system: base24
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
profile_path = os.path.normpath(path + ("/../custom_profiles" if len(sys.argv) > 1 else "") + "/base24")
os.makedirs(profile_path, exist_ok=True)

colors = {
    "ANSIBlackColor": "0.09803922 0.09803922 0.09803922",
    "ANSIRedColor": "0.67450980 0.54117647 0.54901961",
    "ANSIGreenColor": "0.54117647 0.67450980 0.54509804",
    "ANSIYellowColor": "0.67450980 0.66274510 0.54117647",
    "ANSIBlueColor": "0.56078431 0.54117647 0.67450980",
    "ANSIMagentaColor": "0.67450980 0.54117647 0.67450980",
    "ANSICyanColor": "0.54117647 0.67058824 0.67450980",
    "ANSIWhiteColor": "0.90588235 0.90588235 0.90588235",
    "ANSIBrightBlackColor": "0.22352941 0.22352941 0.22352941",
    "ANSIBrightRedColor": "0.76862745 0.61960784 0.62745098",
    "ANSIBrightGreenColor": "0.61960784 0.76862745 0.62352941",
    "ANSIBrightYellowColor": "0.76862745 0.75686275 0.61960784",
    "ANSIBrightBlueColor": "0.63921569 0.61960784 0.76862745",
    "ANSIBrightMagentaColor": "0.76862745 0.61960784 0.76862745",
    "ANSIBrightCyanColor": "0.61960784 0.76470588 0.76862745",
    "ANSIBrightWhiteColor": "0.94117647 0.94117647 0.94117647",
    "BackgroundColor": "0.05882353 0.05882353 0.05882353",
    "TextColor": "0.79215686 0.79215686 0.79215686",
    "TextBoldColor": "0.79215686 0.79215686 0.79215686",
    "CursorColor": "0.79215686 0.79215686 0.79215686",
    "SelectionColor": "0.14901961 0.14901961 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mountain"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mountain.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
