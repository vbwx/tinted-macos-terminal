#!/usr/bin/python3
# Lumina Olive Light for macOS Terminal
# License: MIT
# Scheme author: Razik Ikhlef (https://github.com/RazikSF)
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
    "ANSIBlackColor": "0.94117647 0.93725490 0.87843137",
    "ANSIRedColor": "0.54117647 0.12156863 0.12156863",
    "ANSIGreenColor": "0.18823529 0.38431373 0.30588235",
    "ANSIYellowColor": "0.63137255 0.37647059 0.06274510",
    "ANSIBlueColor": "0.19607843 0.39215686 0.63921569",
    "ANSIMagentaColor": "0.38823529 0.33333333 0.62745098",
    "ANSICyanColor": "0.00000000 0.43529412 0.51372549",
    "ANSIWhiteColor": "0.29019608 0.28627451 0.20784314",
    "ANSIBrightBlackColor": "0.83137255 0.82745098 0.77254902",
    "ANSIBrightRedColor": "0.39215686 0.12549020 0.11764706",
    "ANSIBrightGreenColor": "0.00000000 0.31764706 0.22352941",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.11764706 0.31372549 0.54901961",
    "ANSIBrightMagentaColor": "0.46274510 0.22745098 0.44705882",
    "ANSIBrightCyanColor": "0.00000000 0.34901961 0.41568627",
    "ANSIBrightWhiteColor": "0.18823529 0.18039216 0.08627451",
    "BackgroundColor": "0.96862745 0.96470588 0.89803922",
    "TextColor": "0.18823529 0.18039216 0.08627451",
    "TextBoldColor": "0.18823529 0.18039216 0.08627451",
    "CursorColor": "0.18823529 0.18039216 0.08627451",
    "SelectionColor": "0.89803922 0.89411765 0.83529412"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Olive Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Olive Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
