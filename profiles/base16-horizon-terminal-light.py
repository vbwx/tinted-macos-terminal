#!/usr/bin/python3
# Horizon Terminal Light for macOS Terminal
# License: MIT
# Scheme author: Michaël Ball (http://github.com/michael-ball/)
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
    "ANSIBlackColor": "0.98039216 0.85490196 0.81960784",
    "ANSIRedColor": "0.91372549 0.33725490 0.47058824",
    "ANSIGreenColor": "0.16078431 0.82745098 0.59607843",
    "ANSIYellowColor": "0.98039216 0.85490196 0.81960784",
    "ANSIBlueColor": "0.14901961 0.73333333 0.85098039",
    "ANSIMagentaColor": "0.93333333 0.39215686 0.67450980",
    "ANSICyanColor": "0.34901961 0.88235294 0.89019608",
    "ANSIWhiteColor": "0.18823529 0.17254902 0.17647059",
    "ANSIBrightBlackColor": "0.74117647 0.70196078 0.69411765",
    "ANSIBrightRedColor": "0.91372549 0.33725490 0.47058824",
    "ANSIBrightGreenColor": "0.16078431 0.82745098 0.59607843",
    "ANSIBrightYellowColor": "0.98039216 0.85490196 0.81960784",
    "ANSIBrightBlueColor": "0.14901961 0.73333333 0.85098039",
    "ANSIBrightMagentaColor": "0.93333333 0.39215686 0.67450980",
    "ANSIBrightCyanColor": "0.34901961 0.88235294 0.89019608",
    "ANSIBrightWhiteColor": "0.12549020 0.10980392 0.11372549",
    "BackgroundColor": "0.99215686 0.94117647 0.92941176",
    "TextColor": "0.25098039 0.23529412 0.23921569",
    "TextBoldColor": "0.25098039 0.23529412 0.23921569",
    "CursorColor": "0.25098039 0.23529412 0.23921569",
    "SelectionColor": "0.97647059 0.79607843 0.74509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Horizon Terminal Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Horizon Terminal Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
