#!/usr/bin/python3
# Equilibrium Gray Dark for macOS Terminal
# License: MIT
# Scheme author: Carlo Abelli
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
    "ANSIBlackColor": "0.10588235 0.10588235 0.10588235",
    "ANSIRedColor": "0.94117647 0.26274510 0.22352941",
    "ANSIGreenColor": "0.49803922 0.54509804 0.00000000",
    "ANSIYellowColor": "0.73333333 0.53333333 0.00392157",
    "ANSIBlueColor": "0.00000000 0.55294118 0.81960784",
    "ANSIMagentaColor": "0.41568627 0.49803922 0.82352941",
    "ANSICyanColor": "0.00000000 0.58039216 0.54509804",
    "ANSIWhiteColor": "0.77647059 0.77647059 0.77647059",
    "ANSIBrightBlackColor": "0.46666667 0.46666667 0.46666667",
    "ANSIBrightRedColor": "0.94117647 0.26274510 0.22352941",
    "ANSIBrightGreenColor": "0.49803922 0.54509804 0.00000000",
    "ANSIBrightYellowColor": "0.73333333 0.53333333 0.00392157",
    "ANSIBrightBlueColor": "0.00000000 0.55294118 0.81960784",
    "ANSIBrightMagentaColor": "0.41568627 0.49803922 0.82352941",
    "ANSIBrightCyanColor": "0.00000000 0.58039216 0.54509804",
    "ANSIBrightWhiteColor": "0.88627451 0.88627451 0.88627451",
    "BackgroundColor": "0.06666667 0.06666667 0.06666667",
    "TextColor": "0.67058824 0.67058824 0.67058824",
    "TextBoldColor": "0.67058824 0.67058824 0.67058824",
    "CursorColor": "0.67058824 0.67058824 0.67058824",
    "SelectionColor": "0.14901961 0.14901961 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Equilibrium Gray Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Equilibrium Gray Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
