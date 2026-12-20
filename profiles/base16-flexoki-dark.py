#!/usr/bin/python3
# Flexoki Dark for macOS Terminal
# License: MIT
# Scheme author: Steph Ango (https://github.com/kepano/flexoki)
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
    "ANSIBlackColor": "0.10980392 0.10588235 0.10196078",
    "ANSIRedColor": "0.81960784 0.30196078 0.25490196",
    "ANSIGreenColor": "0.52941176 0.60392157 0.22352941",
    "ANSIYellowColor": "0.81568627 0.63529412 0.08235294",
    "ANSIBlueColor": "0.26274510 0.52156863 0.74509804",
    "ANSIMagentaColor": "0.54509804 0.49411765 0.78431373",
    "ANSICyanColor": "0.22745098 0.66274510 0.62352941",
    "ANSIWhiteColor": "0.90196078 0.89411765 0.85098039",
    "ANSIBrightBlackColor": "0.34117647 0.33725490 0.32549020",
    "ANSIBrightRedColor": "0.81960784 0.30196078 0.25490196",
    "ANSIBrightGreenColor": "0.52941176 0.60392157 0.22352941",
    "ANSIBrightYellowColor": "0.81568627 0.63529412 0.08235294",
    "ANSIBrightBlueColor": "0.26274510 0.52156863 0.74509804",
    "ANSIBrightMagentaColor": "0.54509804 0.49411765 0.78431373",
    "ANSIBrightCyanColor": "0.22745098 0.66274510 0.62352941",
    "ANSIBrightWhiteColor": "1.00000000 0.98823529 0.94117647",
    "BackgroundColor": "0.06274510 0.05882353 0.05882353",
    "TextColor": "0.80784314 0.80392157 0.76470588",
    "TextBoldColor": "0.80784314 0.80392157 0.76470588",
    "CursorColor": "0.80784314 0.80392157 0.76470588",
    "SelectionColor": "0.15686275 0.15294118 0.14901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Flexoki Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Flexoki Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
