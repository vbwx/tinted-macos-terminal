#!/usr/bin/python3
# Tango for macOS Terminal
# License: MIT
# Scheme author: @Schnouki, based on the Tango Desktop Project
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
    "ANSIBlackColor": "0.54117647 0.88627451 0.20392157",
    "ANSIRedColor": "0.80000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.30588235 0.60392157 0.02352941",
    "ANSIYellowColor": "0.76862745 0.62745098 0.00000000",
    "ANSIBlueColor": "0.20392157 0.39607843 0.64313725",
    "ANSIMagentaColor": "0.45882353 0.31372549 0.48235294",
    "ANSICyanColor": "0.02352941 0.59607843 0.60392157",
    "ANSIWhiteColor": "0.67843137 0.49803922 0.65882353",
    "ANSIBrightBlackColor": "0.33333333 0.34117647 0.32549020",
    "ANSIBrightRedColor": "0.80000000 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.30588235 0.60392157 0.02352941",
    "ANSIBrightYellowColor": "0.76862745 0.62745098 0.00000000",
    "ANSIBrightBlueColor": "0.20392157 0.39607843 0.64313725",
    "ANSIBrightMagentaColor": "0.45882353 0.31372549 0.48235294",
    "ANSIBrightCyanColor": "0.02352941 0.59607843 0.60392157",
    "ANSIBrightWhiteColor": "0.93333333 0.93333333 0.92549020",
    "BackgroundColor": "0.18039216 0.20392157 0.21176471",
    "TextColor": "0.82745098 0.84313725 0.81176471",
    "TextBoldColor": "0.82745098 0.84313725 0.81176471",
    "CursorColor": "0.82745098 0.84313725 0.81176471",
    "SelectionColor": "0.98823529 0.91372549 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tango"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tango.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
