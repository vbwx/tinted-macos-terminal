#!/usr/bin/python3
# Tomorrow Night for macOS Terminal
# License: MIT
# Scheme author: Chris Kempson (http://chriskempson.com)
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
    "ANSIBlackColor": "0.15686275 0.16470588 0.18039216",
    "ANSIRedColor": "0.80000000 0.40000000 0.40000000",
    "ANSIGreenColor": "0.70980392 0.74117647 0.40784314",
    "ANSIYellowColor": "0.94117647 0.77647059 0.45490196",
    "ANSIBlueColor": "0.50588235 0.63529412 0.74509804",
    "ANSIMagentaColor": "0.69803922 0.58039216 0.73333333",
    "ANSICyanColor": "0.54117647 0.74509804 0.71764706",
    "ANSIWhiteColor": "0.87843137 0.87843137 0.87843137",
    "ANSIBrightBlackColor": "0.58823529 0.59607843 0.58823529",
    "ANSIBrightRedColor": "0.80000000 0.40000000 0.40000000",
    "ANSIBrightGreenColor": "0.70980392 0.74117647 0.40784314",
    "ANSIBrightYellowColor": "0.94117647 0.77647059 0.45490196",
    "ANSIBrightBlueColor": "0.50588235 0.63529412 0.74509804",
    "ANSIBrightMagentaColor": "0.69803922 0.58039216 0.73333333",
    "ANSIBrightCyanColor": "0.54117647 0.74509804 0.71764706",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.11372549 0.12156863 0.12941176",
    "TextColor": "0.77254902 0.78431373 0.77647059",
    "TextBoldColor": "0.77254902 0.78431373 0.77647059",
    "CursorColor": "0.77254902 0.78431373 0.77647059",
    "SelectionColor": "0.21568627 0.23137255 0.25490196"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tomorrow Night"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tomorrow Night.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
