#!/usr/bin/python3
# Tokyo City Terminal Light for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball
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
    "ANSIBlackColor": "0.96470588 0.96470588 0.97254902",
    "ANSIRedColor": "0.54901961 0.26274510 0.31764706",
    "ANSIGreenColor": "0.20000000 0.38823529 0.36078431",
    "ANSIYellowColor": "0.56078431 0.36862745 0.08235294",
    "ANSIBlueColor": "0.20392157 0.32941176 0.54117647",
    "ANSIMagentaColor": "0.35294118 0.29019608 0.47058824",
    "ANSICyanColor": "0.05882353 0.29411765 0.43137255",
    "ANSIWhiteColor": "0.11372549 0.14509804 0.17254902",
    "ANSIBrightBlackColor": "0.71764706 0.77254902 0.82745098",
    "ANSIBrightRedColor": "0.54901961 0.26274510 0.31764706",
    "ANSIBrightGreenColor": "0.20000000 0.38823529 0.36078431",
    "ANSIBrightYellowColor": "0.56078431 0.36862745 0.08235294",
    "ANSIBrightBlueColor": "0.20392157 0.32941176 0.54117647",
    "ANSIBrightMagentaColor": "0.35294118 0.29019608 0.47058824",
    "ANSIBrightCyanColor": "0.05882353 0.29411765 0.43137255",
    "ANSIBrightWhiteColor": "0.09019608 0.11372549 0.13725490",
    "BackgroundColor": "0.98431373 0.98431373 0.99215686",
    "TextColor": "0.15686275 0.19607843 0.22745098",
    "TextBoldColor": "0.15686275 0.19607843 0.22745098",
    "CursorColor": "0.15686275 0.19607843 0.22745098",
    "SelectionColor": "0.84705882 0.88627451 0.92549020"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Tokyo City Terminal Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Tokyo City Terminal Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
