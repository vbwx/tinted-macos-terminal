#!/usr/bin/python3
# Lavense for macOS Terminal
# License: MIT
# Scheme author: Madeline Hashcube &lt;hashcube.dev&gt;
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
    "ANSIBlackColor": "0.35686275 0.12156863 0.29411765",
    "ANSIRedColor": "0.95686275 0.60392157 0.71372549",
    "ANSIGreenColor": "0.50196078 0.81960784 0.43137255",
    "ANSIYellowColor": "0.87058824 0.69803922 0.31372549",
    "ANSIBlueColor": "0.63921569 0.71764706 0.95294118",
    "ANSIMagentaColor": "0.81568627 0.64313725 0.94117647",
    "ANSICyanColor": "0.32941176 0.81960784 0.73725490",
    "ANSIWhiteColor": "0.76862745 0.70588235 0.74509804",
    "ANSIBrightBlackColor": "0.46666667 0.21568627 0.39215686",
    "ANSIBrightRedColor": "0.97647059 0.76862745 0.82745098",
    "ANSIBrightGreenColor": "0.62352941 0.92549020 0.55686275",
    "ANSIBrightYellowColor": "0.95686275 0.81568627 0.51764706",
    "ANSIBrightBlueColor": "0.78039216 0.83137255 0.97254902",
    "ANSIBrightMagentaColor": "0.88627451 0.78823529 0.96470588",
    "ANSIBrightCyanColor": "0.46666667 0.92941176 0.84313725",
    "ANSIBrightWhiteColor": "0.80392157 0.76862745 0.78823529",
    "BackgroundColor": "0.29803922 0.07843137 0.24313725",
    "TextColor": "0.73725490 0.63921569 0.69803922",
    "TextBoldColor": "0.73725490 0.63921569 0.69803922",
    "CursorColor": "0.73725490 0.63921569 0.69803922",
    "SelectionColor": "0.41568627 0.16862745 0.34509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lavense"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lavense.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
