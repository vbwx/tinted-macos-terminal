#!/usr/bin/python3
# Rippedcasts for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.00000000 0.00000000 0.00000000",
    "ANSIRedColor": "0.80392157 0.68627451 0.58431373",
    "ANSIGreenColor": "0.65490196 1.00000000 0.37647059",
    "ANSIYellowColor": "0.52549020 0.74117647 0.78823529",
    "ANSIBlueColor": "0.45882353 0.64705882 0.69019608",
    "ANSIMagentaColor": "1.00000000 0.45098039 0.99215686",
    "ANSICyanColor": "0.34901961 0.39215686 0.49411765",
    "ANSIWhiteColor": "0.74901961 0.74901961 0.74901961",
    "ANSIBrightBlackColor": "0.48627451 0.48627451 0.48627451",
    "ANSIBrightRedColor": "0.93333333 0.79607843 0.67843137",
    "ANSIBrightGreenColor": "0.73725490 0.93333333 0.40784314",
    "ANSIBrightYellowColor": "0.89803922 0.89803922 0.00000000",
    "ANSIBrightBlueColor": "0.52549020 0.74117647 0.78823529",
    "ANSIBrightMagentaColor": "0.89803922 0.00000000 0.89803922",
    "ANSIBrightCyanColor": "0.54901961 0.60784314 0.76470588",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.16862745 0.16862745 0.16862745",
    "TextColor": "0.65882353 0.65882353 0.65882353",
    "TextBoldColor": "0.65882353 0.65882353 0.65882353",
    "CursorColor": "0.65882353 0.65882353 0.65882353",
    "SelectionColor": "0.40000000 0.40000000 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Rippedcasts"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Rippedcasts.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
