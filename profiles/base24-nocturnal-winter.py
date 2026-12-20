#!/usr/bin/python3
# Nocturnal Winter for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.29803922 0.29803922 0.29803922",
    "ANSIRedColor": "0.94509804 0.17647059 0.32156863",
    "ANSIGreenColor": "0.03137255 0.80392157 0.49019608",
    "ANSIYellowColor": "0.37647059 0.58431373 0.99607843",
    "ANSIBlueColor": "0.18823529 0.50588235 0.87450980",
    "ANSIMagentaColor": "0.99607843 0.16470588 0.42352941",
    "ANSICyanColor": "0.03529412 0.78431373 0.47843137",
    "ANSIWhiteColor": "0.98431373 0.98431373 0.98431373",
    "ANSIBrightBlackColor": "0.61960784 0.61960784 0.61960784",
    "ANSIBrightRedColor": "0.94509804 0.42352941 0.52156863",
    "ANSIBrightGreenColor": "0.03921569 0.90588235 0.55294118",
    "ANSIBrightYellowColor": "0.99607843 0.98431373 0.40392157",
    "ANSIBrightBlueColor": "0.37647059 0.58431373 0.99607843",
    "ANSIBrightMagentaColor": "1.00000000 0.47058824 0.63529412",
    "ANSIBrightCyanColor": "0.03921569 0.90588235 0.55294118",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.05098039 0.05098039 0.09019608",
    "TextColor": "0.86274510 0.86274510 0.86274510",
    "TextBoldColor": "0.86274510 0.86274510 0.86274510",
    "CursorColor": "0.86274510 0.86274510 0.86274510",
    "SelectionColor": "0.49803922 0.49803922 0.49803922"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Nocturnal Winter"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Nocturnal Winter.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
