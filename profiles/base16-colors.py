#!/usr/bin/python3
# Colors for macOS Terminal
# License: MIT
# Scheme author: mrmrs (http://clrs.cc)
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
    "ANSIBlackColor": "0.20000000 0.20000000 0.20000000",
    "ANSIRedColor": "1.00000000 0.25490196 0.21176471",
    "ANSIGreenColor": "0.18039216 0.80000000 0.25098039",
    "ANSIYellowColor": "1.00000000 0.86274510 0.00000000",
    "ANSIBlueColor": "0.00000000 0.45490196 0.85098039",
    "ANSIMagentaColor": "0.69411765 0.05098039 0.78823529",
    "ANSICyanColor": "0.49803922 0.85882353 1.00000000",
    "ANSIWhiteColor": "0.86666667 0.86666667 0.86666667",
    "ANSIBrightBlackColor": "0.46666667 0.46666667 0.46666667",
    "ANSIBrightRedColor": "1.00000000 0.25490196 0.21176471",
    "ANSIBrightGreenColor": "0.18039216 0.80000000 0.25098039",
    "ANSIBrightYellowColor": "1.00000000 0.86274510 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.45490196 0.85098039",
    "ANSIBrightMagentaColor": "0.69411765 0.05098039 0.78823529",
    "ANSIBrightCyanColor": "0.49803922 0.85882353 1.00000000",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.06666667 0.06666667 0.06666667",
    "TextColor": "0.73333333 0.73333333 0.73333333",
    "TextBoldColor": "0.73333333 0.73333333 0.73333333",
    "CursorColor": "0.73333333 0.73333333 0.73333333",
    "SelectionColor": "0.33333333 0.33333333 0.33333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Colors"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Colors.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
