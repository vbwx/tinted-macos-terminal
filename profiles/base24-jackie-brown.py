#!/usr/bin/python3
# Jackie Brown for macOS Terminal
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
    "ANSIBlackColor": "0.17254902 0.11372549 0.08627451",
    "ANSIRedColor": "0.93725490 0.34117647 0.20392157",
    "ANSIGreenColor": "0.16862745 0.68627451 0.16862745",
    "ANSIYellowColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBlueColor": "0.14117647 0.42745098 0.69803922",
    "ANSIMagentaColor": "0.81176471 0.36862745 0.75294118",
    "ANSICyanColor": "0.00000000 0.67450980 0.93333333",
    "ANSIWhiteColor": "0.74901961 0.74901961 0.74901961",
    "ANSIBrightBlackColor": "0.48627451 0.48627451 0.48627451",
    "ANSIBrightRedColor": "0.89803922 0.00000000 0.00000000",
    "ANSIBrightGreenColor": "0.52549020 0.65882353 0.24313725",
    "ANSIBrightYellowColor": "0.89803922 0.89803922 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.00000000 1.00000000",
    "ANSIBrightMagentaColor": "0.89803922 0.00000000 0.89803922",
    "ANSIBrightCyanColor": "0.00000000 0.89803922 0.89803922",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.17254902 0.10980392 0.08235294",
    "TextColor": "0.65882353 0.65882353 0.65882353",
    "TextBoldColor": "0.65882353 0.65882353 0.65882353",
    "CursorColor": "0.65882353 0.65882353 0.65882353",
    "SelectionColor": "0.40000000 0.40000000 0.40000000"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Jackie Brown"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Jackie Brown.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
