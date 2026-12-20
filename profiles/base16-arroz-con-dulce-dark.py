#!/usr/bin/python3
# Arroz con Dulce Dark for macOS Terminal
# License: MIT
# Scheme author: Richard Martinez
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
    "ANSIBlackColor": "0.17254902 0.10196078 0.07450980",
    "ANSIRedColor": "0.87843137 0.47843137 0.54117647",
    "ANSIGreenColor": "0.83137255 0.47843137 0.31372549",
    "ANSIYellowColor": "0.85098039 0.64313725 0.25490196",
    "ANSIBlueColor": "0.72549020 0.60392157 0.78431373",
    "ANSIMagentaColor": "0.83529412 0.54117647 0.70588235",
    "ANSICyanColor": "0.85098039 0.50980392 0.46274510",
    "ANSIWhiteColor": "0.97254902 0.92156863 0.82745098",
    "ANSIBrightBlackColor": "0.66274510 0.52156863 0.40784314",
    "ANSIBrightRedColor": "0.87843137 0.47843137 0.54117647",
    "ANSIBrightGreenColor": "0.83137255 0.47843137 0.31372549",
    "ANSIBrightYellowColor": "0.85098039 0.64313725 0.25490196",
    "ANSIBrightBlueColor": "0.72549020 0.60392157 0.78431373",
    "ANSIBrightMagentaColor": "0.83529412 0.54117647 0.70588235",
    "ANSIBrightCyanColor": "0.85098039 0.50980392 0.46274510",
    "ANSIBrightWhiteColor": "1.00000000 0.97254902 0.90588235",
    "BackgroundColor": "0.12941176 0.07843137 0.05882353",
    "TextColor": "0.94901961 0.87450980 0.75294118",
    "TextBoldColor": "0.94901961 0.87450980 0.75294118",
    "CursorColor": "0.94901961 0.87450980 0.75294118",
    "SelectionColor": "0.23137255 0.14117647 0.10196078"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Arroz con Dulce Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Arroz con Dulce Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
