#!/usr/bin/python3
# Man Page for macOS Terminal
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
    "ANSIRedColor": "0.80000000 0.00000000 0.00000000",
    "ANSIGreenColor": "0.00000000 0.65098039 0.00000000",
    "ANSIYellowColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBlueColor": "0.00000000 0.00000000 0.69803922",
    "ANSIMagentaColor": "0.69803922 0.00000000 0.69803922",
    "ANSICyanColor": "0.00000000 0.65098039 0.69803922",
    "ANSIWhiteColor": "0.80000000 0.80000000 0.80000000",
    "ANSIBrightBlackColor": "0.49803922 0.49803922 0.49803922",
    "ANSIBrightRedColor": "0.89803922 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.00000000 0.85098039 0.00000000",
    "ANSIBrightYellowColor": "0.89803922 0.89803922 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBrightMagentaColor": "0.89803922 0.00000000 0.89803922",
    "ANSIBrightCyanColor": "0.00000000 0.89803922 0.89803922",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.99607843 0.95686275 0.61176471",
    "TextColor": "0.69803922 0.69803922 0.69803922",
    "TextBoldColor": "0.69803922 0.69803922 0.69803922",
    "CursorColor": "0.69803922 0.69803922 0.69803922",
    "SelectionColor": "0.40000000 0.40000000 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Man Page"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Man Page.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
