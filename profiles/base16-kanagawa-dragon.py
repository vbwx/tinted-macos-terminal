#!/usr/bin/python3
# Kanagawa Dragon for macOS Terminal
# License: MIT
# Scheme author: Stefan Weigl-Bosker (https://github.com/sweiglbosker), Tommaso Laurenzi (https://github.com/rebelot/kanagawa.nvim)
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
    "ANSIBlackColor": "0.15686275 0.15294118 0.15294118",
    "ANSIRedColor": "0.76862745 0.45490196 0.43137255",
    "ANSIGreenColor": "0.54117647 0.60392157 0.48235294",
    "ANSIYellowColor": "0.76862745 0.69803922 0.54117647",
    "ANSIBlueColor": "0.54509804 0.64313725 0.69019608",
    "ANSIMagentaColor": "0.63529412 0.57254902 0.63921569",
    "ANSICyanColor": "0.55686275 0.64313725 0.63529412",
    "ANSIWhiteColor": "0.78431373 0.75294118 0.57647059",
    "ANSIBrightBlackColor": "0.38431373 0.36862745 0.35294118",
    "ANSIBrightRedColor": "0.76862745 0.45490196 0.43137255",
    "ANSIBrightGreenColor": "0.54117647 0.60392157 0.48235294",
    "ANSIBrightYellowColor": "0.76862745 0.69803922 0.54117647",
    "ANSIBrightBlueColor": "0.54509804 0.64313725 0.69019608",
    "ANSIBrightMagentaColor": "0.63529412 0.57254902 0.63921569",
    "ANSIBrightCyanColor": "0.55686275 0.64313725 0.63529412",
    "ANSIBrightWhiteColor": "0.77254902 0.78823529 0.77254902",
    "BackgroundColor": "0.09411765 0.08627451 0.08627451",
    "TextColor": "0.77254902 0.78823529 0.77254902",
    "TextBoldColor": "0.77254902 0.78823529 0.77254902",
    "CursorColor": "0.77254902 0.78823529 0.77254902",
    "SelectionColor": "0.22352941 0.21960784 0.21176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Kanagawa Dragon"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Kanagawa Dragon.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
