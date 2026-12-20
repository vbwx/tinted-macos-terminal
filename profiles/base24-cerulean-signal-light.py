#!/usr/bin/python3
# Cerulean Signal Light for macOS Terminal
# License: MIT
# Scheme author: Aaron Colichia (https://aaron.colichia.org/)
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
    "ANSIBlackColor": "0.93333333 0.95686275 0.98431373",
    "ANSIRedColor": "0.70588235 0.13725490 0.23921569",
    "ANSIGreenColor": "0.09019608 0.47450980 0.36862745",
    "ANSIYellowColor": "0.43529412 0.38823529 0.00000000",
    "ANSIBlueColor": "0.00000000 0.43529412 0.65882353",
    "ANSIMagentaColor": "0.62745098 0.00000000 0.49019608",
    "ANSICyanColor": "0.00000000 0.44705882 0.49411765",
    "ANSIWhiteColor": "0.12549020 0.16862745 0.22745098",
    "ANSIBrightBlackColor": "0.38823529 0.44705882 0.52941176",
    "ANSIBrightRedColor": "0.78039216 0.20784314 0.30196078",
    "ANSIBrightGreenColor": "0.14117647 0.48235294 0.30588235",
    "ANSIBrightYellowColor": "0.48235294 0.39607843 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.47058824 0.70980392",
    "ANSIBrightMagentaColor": "0.70980392 0.07843137 0.61960784",
    "ANSIBrightCyanColor": "0.00000000 0.46666667 0.52941176",
    "ANSIBrightWhiteColor": "0.07843137 0.11372549 0.16470588",
    "BackgroundColor": "0.96862745 0.97647059 0.98823529",
    "TextColor": "0.13725490 0.16862745 0.21960784",
    "TextBoldColor": "0.13725490 0.16862745 0.21960784",
    "CursorColor": "0.13725490 0.16862745 0.21960784",
    "SelectionColor": "0.86666667 0.90588235 0.94509804"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cerulean Signal Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cerulean Signal Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
