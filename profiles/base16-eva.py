#!/usr/bin/python3
# Eva for macOS Terminal
# License: MIT
# Scheme author: kjakapat (https://github.com/kjakapat)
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
    "ANSIBlackColor": "0.23921569 0.33725490 0.43529412",
    "ANSIRedColor": "0.76862745 0.40392157 0.42352941",
    "ANSIGreenColor": "0.40000000 1.00000000 0.40000000",
    "ANSIYellowColor": "1.00000000 1.00000000 0.40000000",
    "ANSIBlueColor": "0.08235294 0.95686275 0.93333333",
    "ANSIMagentaColor": "0.61176471 0.42352941 0.82745098",
    "ANSICyanColor": "0.29411765 0.56078431 0.46666667",
    "ANSIWhiteColor": "0.83921569 0.84313725 0.85098039",
    "ANSIBrightBlackColor": "0.33333333 0.47450980 0.61176471",
    "ANSIBrightRedColor": "0.76862745 0.40392157 0.42352941",
    "ANSIBrightGreenColor": "0.40000000 1.00000000 0.40000000",
    "ANSIBrightYellowColor": "1.00000000 1.00000000 0.40000000",
    "ANSIBrightBlueColor": "0.08235294 0.95686275 0.93333333",
    "ANSIBrightMagentaColor": "0.61176471 0.42352941 0.82745098",
    "ANSIBrightCyanColor": "0.29411765 0.56078431 0.46666667",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.16470588 0.23137255 0.30196078",
    "TextColor": "0.62352941 0.63529412 0.65098039",
    "TextBoldColor": "0.62352941 0.63529412 0.65098039",
    "CursorColor": "0.62352941 0.63529412 0.65098039",
    "SelectionColor": "0.29411765 0.41176471 0.53333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Eva"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Eva.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
