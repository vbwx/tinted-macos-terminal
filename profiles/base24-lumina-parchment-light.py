#!/usr/bin/python3
# Lumina Parchment Light for macOS Terminal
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
    "ANSIBlackColor": "0.93725490 0.91372549 0.85882353",
    "ANSIRedColor": "0.56862745 0.16078431 0.09411765",
    "ANSIGreenColor": "0.17647059 0.45098039 0.25490196",
    "ANSIYellowColor": "0.39607843 0.28627451 0.20784314",
    "ANSIBlueColor": "0.18039216 0.37254902 0.69019608",
    "ANSIMagentaColor": "0.38431373 0.33333333 0.61568627",
    "ANSICyanColor": "0.00000000 0.43137255 0.50588235",
    "ANSIWhiteColor": "0.32156863 0.27450980 0.17647059",
    "ANSIBrightBlackColor": "0.82745098 0.80392157 0.74901961",
    "ANSIBrightRedColor": "0.41960784 0.15686275 0.10980392",
    "ANSIBrightGreenColor": "0.09803922 0.36862745 0.18431373",
    "ANSIBrightYellowColor": "0.37254902 0.18431373 0.00000000",
    "ANSIBrightBlueColor": "0.15686275 0.30196078 0.54117647",
    "ANSIBrightMagentaColor": "0.41960784 0.21568627 0.43921569",
    "ANSIBrightCyanColor": "0.00000000 0.34509804 0.40784314",
    "ANSIBrightWhiteColor": "0.20784314 0.14509804 0.08627451",
    "BackgroundColor": "0.97647059 0.93725490 0.85490196",
    "TextColor": "0.20784314 0.14509804 0.08627451",
    "TextBoldColor": "0.20784314 0.14509804 0.08627451",
    "CursorColor": "0.20784314 0.14509804 0.08627451",
    "SelectionColor": "0.89411765 0.86666667 0.81176471"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Parchment Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Parchment Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
