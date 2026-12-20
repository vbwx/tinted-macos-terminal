#!/usr/bin/python3
# Windows 10 Light for macOS Terminal
# License: MIT
# Scheme author: Fergus Collins (https://github.com/ferguscollins)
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
    "ANSIBlackColor": "0.89803922 0.89803922 0.89803922",
    "ANSIRedColor": "0.77254902 0.05882353 0.12156863",
    "ANSIGreenColor": "0.07450980 0.63137255 0.05490196",
    "ANSIYellowColor": "0.75686275 0.61176471 0.00000000",
    "ANSIBlueColor": "0.00000000 0.21568627 0.85490196",
    "ANSIMagentaColor": "0.53333333 0.09019608 0.59607843",
    "ANSICyanColor": "0.22745098 0.58823529 0.86666667",
    "ANSIWhiteColor": "0.25490196 0.25490196 0.25490196",
    "ANSIBrightBlackColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightRedColor": "0.77254902 0.05882353 0.12156863",
    "ANSIBrightGreenColor": "0.07450980 0.63137255 0.05490196",
    "ANSIBrightYellowColor": "0.75686275 0.61176471 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.21568627 0.85490196",
    "ANSIBrightMagentaColor": "0.53333333 0.09019608 0.59607843",
    "ANSIBrightCyanColor": "0.22745098 0.58823529 0.86666667",
    "ANSIBrightWhiteColor": "0.04705882 0.04705882 0.04705882",
    "BackgroundColor": "0.94901961 0.94901961 0.94901961",
    "TextColor": "0.46274510 0.46274510 0.46274510",
    "TextBoldColor": "0.46274510 0.46274510 0.46274510",
    "CursorColor": "0.46274510 0.46274510 0.46274510",
    "SelectionColor": "0.85098039 0.85098039 0.85098039"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Windows 10 Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Windows 10 Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
