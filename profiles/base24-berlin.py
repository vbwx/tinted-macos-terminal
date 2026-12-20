#!/usr/bin/python3
# Berlin for macOS Terminal
# License: MIT
# Scheme author: xscriptor (https://github.com/xscriptor)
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
    "ANSIBlackColor": "0.05490196 0.05490196 0.05490196",
    "ANSIRedColor": "0.60000000 0.60000000 0.60000000",
    "ANSIGreenColor": "0.73333333 0.73333333 0.73333333",
    "ANSIYellowColor": "0.86666667 0.86666667 0.86666667",
    "ANSIBlueColor": "0.53333333 0.53333333 0.53333333",
    "ANSIMagentaColor": "0.66666667 0.66666667 0.66666667",
    "ANSICyanColor": "0.80000000 0.80000000 0.80000000",
    "ANSIWhiteColor": "0.83921569 0.83921569 0.83921569",
    "ANSIBrightBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIBrightRedColor": "0.73333333 0.73333333 0.73333333",
    "ANSIBrightGreenColor": "0.86666667 0.86666667 0.86666667",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 1.00000000",
    "ANSIBrightBlueColor": "0.66666667 0.66666667 0.66666667",
    "ANSIBrightMagentaColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightCyanColor": "0.93333333 0.93333333 0.93333333",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.00000000 0.00000000 0.00000000",
    "TextColor": "0.80000000 0.80000000 0.80000000",
    "TextBoldColor": "0.80000000 0.80000000 0.80000000",
    "CursorColor": "0.80000000 0.80000000 0.80000000",
    "SelectionColor": "0.09411765 0.09411765 0.09411765"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Berlin"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Berlin.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
