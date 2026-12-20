#!/usr/bin/python3
# selenized-light for macOS Terminal
# License: MIT
# Scheme author: Jan Warchol (https://github.com/jan-warchol/selenized) / adapted to base16 by ali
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
    "ANSIBlackColor": "0.92549020 0.89019608 0.80000000",
    "ANSIRedColor": "0.80000000 0.09019608 0.16078431",
    "ANSIGreenColor": "0.25882353 0.54509804 0.00000000",
    "ANSIYellowColor": "0.65490196 0.51372549 0.00000000",
    "ANSIBlueColor": "0.00000000 0.42745098 0.80784314",
    "ANSIMagentaColor": "0.50980392 0.36470588 0.75294118",
    "ANSICyanColor": "0.00000000 0.59215686 0.54117647",
    "ANSIWhiteColor": "0.22745098 0.30196078 0.32549020",
    "ANSIBrightBlackColor": "0.56470588 0.60000000 0.58431373",
    "ANSIBrightRedColor": "0.80000000 0.09019608 0.16078431",
    "ANSIBrightGreenColor": "0.25882353 0.54509804 0.00000000",
    "ANSIBrightYellowColor": "0.65490196 0.51372549 0.00000000",
    "ANSIBrightBlueColor": "0.00000000 0.42745098 0.80784314",
    "ANSIBrightMagentaColor": "0.50980392 0.36470588 0.75294118",
    "ANSIBrightCyanColor": "0.00000000 0.59215686 0.54117647",
    "ANSIBrightWhiteColor": "0.22745098 0.30196078 0.32549020",
    "BackgroundColor": "0.98431373 0.95294118 0.85882353",
    "TextColor": "0.32549020 0.40392157 0.42745098",
    "TextBoldColor": "0.32549020 0.40392157 0.42745098",
    "CursorColor": "0.32549020 0.40392157 0.42745098",
    "SelectionColor": "0.83529412 0.80392157 0.71372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "selenized-light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "selenized-light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
