#!/usr/bin/python3
# Hardcore for macOS Terminal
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
    "ANSIBlackColor": "0.07843137 0.07843137 0.07843137",
    "ANSIRedColor": "1.00000000 0.33333333 0.33333333",
    "ANSIGreenColor": "0.59607843 0.92549020 0.39607843",
    "ANSIYellowColor": "0.20000000 0.73333333 1.00000000",
    "ANSIBlueColor": "0.00000000 0.66666667 1.00000000",
    "ANSIMagentaColor": "0.66666667 0.53333333 1.00000000",
    "ANSICyanColor": "0.53333333 0.86666667 1.00000000",
    "ANSIWhiteColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightBlackColor": "0.38823529 0.38823529 0.38823529",
    "ANSIBrightRedColor": "1.00000000 0.53333333 0.53333333",
    "ANSIBrightGreenColor": "0.71372549 0.94901961 0.57254902",
    "ANSIBrightYellowColor": "1.00000000 0.85098039 0.40000000",
    "ANSIBrightBlueColor": "0.20000000 0.73333333 1.00000000",
    "ANSIBrightMagentaColor": "0.80784314 0.73333333 1.00000000",
    "ANSIBrightCyanColor": "0.73333333 0.92549020 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.06666667 0.06666667 0.06666667",
    "TextColor": "0.66274510 0.66274510 0.66274510",
    "TextBoldColor": "0.66274510 0.66274510 0.66274510",
    "CursorColor": "0.66274510 0.66274510 0.66274510",
    "SelectionColor": "0.25490196 0.25490196 0.25490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hardcore"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hardcore.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
