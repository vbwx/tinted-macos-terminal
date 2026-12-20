#!/usr/bin/python3
# Aftertaerm for macOS Terminal
# License: MIT
# Scheme author: Radek Polasek (https://github.com/radekp31), based on Taerminal by cozywigwam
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
    "ANSIBlackColor": "0.18823529 0.19607843 0.20392157",
    "ANSIRedColor": "1.00000000 0.53333333 0.47058824",
    "ANSIGreenColor": "0.70588235 0.98431373 0.45098039",
    "ANSIYellowColor": "1.00000000 0.98823529 0.71764706",
    "ANSIBlueColor": "0.54509804 0.73725490 0.89803922",
    "ANSIMagentaColor": "1.00000000 0.69803922 0.99607843",
    "ANSICyanColor": "0.63529412 0.88235294 0.97254902",
    "ANSIWhiteColor": "0.94509804 0.94509804 0.94509804",
    "ANSIBrightBlackColor": "0.43529412 0.43529412 0.43529412",
    "ANSIBrightRedColor": "1.00000000 0.53333333 0.47058824",
    "ANSIBrightGreenColor": "0.70588235 0.98431373 0.45098039",
    "ANSIBrightYellowColor": "1.00000000 0.98823529 0.71764706",
    "ANSIBrightBlueColor": "0.54509804 0.73725490 0.89803922",
    "ANSIBrightMagentaColor": "1.00000000 0.69803922 0.99607843",
    "ANSIBrightCyanColor": "0.63529412 0.88235294 0.97254902",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.14901961 0.15686275 0.16470588",
    "TextColor": "0.94117647 0.94117647 0.94117647",
    "TextBoldColor": "0.94117647 0.94117647 0.94117647",
    "CursorColor": "0.94117647 0.94117647 0.94117647",
    "SelectionColor": "0.23529412 0.24313725 0.25490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Aftertaerm"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Aftertaerm.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
