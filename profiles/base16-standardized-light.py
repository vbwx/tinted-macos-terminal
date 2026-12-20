#!/usr/bin/python3
# standardized-light for macOS Terminal
# License: MIT
# Scheme author: ali (https://github.com/ali-githb/base16-standardized-scheme)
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
    "ANSIBlackColor": "0.93333333 0.93333333 0.93333333",
    "ANSIRedColor": "0.81568627 0.24313725 0.24313725",
    "ANSIGreenColor": "0.19215686 0.52549020 0.12156863",
    "ANSIYellowColor": "0.67843137 0.50980392 0.00000000",
    "ANSIBlueColor": "0.19215686 0.45098039 0.77254902",
    "ANSIMagentaColor": "0.61960784 0.34117647 0.76078431",
    "ANSICyanColor": "0.00000000 0.60000000 0.56078431",
    "ANSIWhiteColor": "0.20000000 0.20000000 0.20000000",
    "ANSIBrightBlackColor": "0.46274510 0.46274510 0.46274510",
    "ANSIBrightRedColor": "0.81568627 0.24313725 0.24313725",
    "ANSIBrightGreenColor": "0.19215686 0.52549020 0.12156863",
    "ANSIBrightYellowColor": "0.67843137 0.50980392 0.00000000",
    "ANSIBrightBlueColor": "0.19215686 0.45098039 0.77254902",
    "ANSIBrightMagentaColor": "0.61960784 0.34117647 0.76078431",
    "ANSIBrightCyanColor": "0.00000000 0.60000000 0.56078431",
    "ANSIBrightWhiteColor": "0.13333333 0.13333333 0.13333333",
    "BackgroundColor": "1.00000000 1.00000000 1.00000000",
    "TextColor": "0.26666667 0.26666667 0.26666667",
    "TextBoldColor": "0.26666667 0.26666667 0.26666667",
    "CursorColor": "0.26666667 0.26666667 0.26666667",
    "SelectionColor": "0.80000000 0.80000000 0.80000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "standardized-light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "standardized-light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
