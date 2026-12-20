#!/usr/bin/python3
# Github Dark High Contrast for macOS Terminal
# License: MIT
# Scheme author: Tinted Theming (https://github.com/tinted-theming)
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
    "ANSIBlackColor": "0.08235294 0.10588235 0.13725490",
    "ANSIRedColor": "1.00000000 0.58039216 0.57254902",
    "ANSIGreenColor": "0.15686275 0.84313725 0.31764706",
    "ANSIYellowColor": "0.94117647 0.71764706 0.18431373",
    "ANSIBlueColor": "0.44313725 0.71764706 1.00000000",
    "ANSIMagentaColor": "0.79607843 0.61960784 1.00000000",
    "ANSICyanColor": "0.22352941 0.77254902 0.81176471",
    "ANSIWhiteColor": "0.94117647 0.96470588 0.98823529",
    "ANSIBrightBlackColor": "0.39607843 0.42352941 0.46274510",
    "ANSIBrightRedColor": "1.00000000 0.58039216 0.57254902",
    "ANSIBrightGreenColor": "0.15686275 0.84313725 0.31764706",
    "ANSIBrightYellowColor": "0.94117647 0.71764706 0.18431373",
    "ANSIBrightBlueColor": "0.44313725 0.71764706 1.00000000",
    "ANSIBrightMagentaColor": "0.79607843 0.61960784 1.00000000",
    "ANSIBrightCyanColor": "0.22352941 0.77254902 0.81176471",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05098039 0.06666667 0.09019608",
    "TextColor": "0.81960784 0.84313725 0.87843137",
    "TextBoldColor": "0.81960784 0.84313725 0.87843137",
    "CursorColor": "0.81960784 0.84313725 0.87843137",
    "SelectionColor": "0.18431373 0.21568627 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Github Dark High Contrast"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Github Dark High Contrast.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
