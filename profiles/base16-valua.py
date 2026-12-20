#!/usr/bin/python3
# Valua for macOS Terminal
# License: MIT
# Scheme author: Nonetrix (https://github.com/nonetrix)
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
    "ANSIBlackColor": "0.12941176 0.19215686 0.19607843",
    "ANSIRedColor": "0.84313725 0.34509804 0.43137255",
    "ANSIGreenColor": "0.34901961 0.83921569 0.47058824",
    "ANSIYellowColor": "0.87450980 0.90588235 0.32941176",
    "ANSIBlueColor": "0.30588235 0.82352941 0.82352941",
    "ANSIMagentaColor": "0.65882353 0.45490196 0.87843137",
    "ANSICyanColor": "0.46274510 0.85882353 0.82352941",
    "ANSIWhiteColor": "0.64705882 0.79607843 0.72549020",
    "ANSIBrightBlackColor": "0.24313725 0.36078431 0.32549020",
    "ANSIBrightRedColor": "0.84313725 0.34509804 0.43137255",
    "ANSIBrightGreenColor": "0.34901961 0.83921569 0.47058824",
    "ANSIBrightYellowColor": "0.87450980 0.90588235 0.32941176",
    "ANSIBrightBlueColor": "0.30588235 0.82352941 0.82352941",
    "ANSIBrightMagentaColor": "0.65882353 0.45490196 0.87843137",
    "ANSIBrightCyanColor": "0.46274510 0.85882353 0.82352941",
    "ANSIBrightWhiteColor": "0.66666667 0.79607843 0.79607843",
    "BackgroundColor": "0.07450980 0.12156863 0.12156863",
    "TextColor": "0.59607843 0.75686275 0.63921569",
    "TextBoldColor": "0.59607843 0.75686275 0.63921569",
    "CursorColor": "0.59607843 0.75686275 0.63921569",
    "SelectionColor": "0.15294118 0.23921569 0.23529412"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Valua"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Valua.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
