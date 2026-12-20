#!/usr/bin/python3
# Mission Brogue for macOS Terminal
# License: MIT
# Scheme author: Thomas Leon Highbaugh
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
    "ANSIBlackColor": "0.23137255 0.28627451 0.32941176",
    "ANSIRedColor": "0.93725490 0.66274510 0.66274510",
    "ANSIGreenColor": "0.54901961 0.83137255 0.69019608",
    "ANSIYellowColor": "0.87843137 0.72156863 0.54117647",
    "ANSIBlueColor": "0.63529412 0.77254902 0.99215686",
    "ANSIMagentaColor": "0.80000000 0.71764706 0.85882353",
    "ANSICyanColor": "0.57647059 0.87450980 0.92549020",
    "ANSIWhiteColor": "0.67058824 0.72549020 0.76862745",
    "ANSIBrightBlackColor": "0.37647059 0.46666667 0.54117647",
    "ANSIBrightRedColor": "0.96470588 0.74901961 0.74901961",
    "ANSIBrightGreenColor": "0.70980392 0.87843137 0.56470588",
    "ANSIBrightYellowColor": "1.00000000 0.94117647 0.69803922",
    "ANSIBrightBlueColor": "0.76470588 0.85098039 0.99215686",
    "ANSIBrightMagentaColor": "0.89019608 0.76470588 0.90196078",
    "ANSIBrightCyanColor": "0.69803922 0.94117647 0.99215686",
    "ANSIBrightWhiteColor": "0.90588235 0.92156863 0.93333333",
    "BackgroundColor": "0.15686275 0.19215686 0.22352941",
    "TextColor": "0.57647059 0.64705882 0.70588235",
    "TextBoldColor": "0.57647059 0.64705882 0.70588235",
    "CursorColor": "0.57647059 0.64705882 0.70588235",
    "SelectionColor": "0.30196078 0.37647059 0.43529412"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Mission Brogue"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Mission Brogue.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
