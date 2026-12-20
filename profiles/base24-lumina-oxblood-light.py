#!/usr/bin/python3
# Lumina Oxblood Light for macOS Terminal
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
    "ANSIBlackColor": "0.98431373 0.91764706 0.92941176",
    "ANSIRedColor": "0.60784314 0.15686275 0.15294118",
    "ANSIGreenColor": "0.13725490 0.46666667 0.25882353",
    "ANSIYellowColor": "0.63137255 0.37647059 0.03921569",
    "ANSIBlueColor": "0.19215686 0.40000000 0.65098039",
    "ANSIMagentaColor": "0.39607843 0.33725490 0.63921569",
    "ANSICyanColor": "0.03137255 0.45098039 0.50196078",
    "ANSIWhiteColor": "0.31764706 0.26666667 0.27450980",
    "ANSIBrightBlackColor": "0.87058824 0.80784314 0.81960784",
    "ANSIBrightRedColor": "0.45098039 0.16078431 0.14901961",
    "ANSIBrightGreenColor": "0.05882353 0.38039216 0.19215686",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.10980392 0.32156863 0.56470588",
    "ANSIBrightMagentaColor": "0.40784314 0.22745098 0.49019608",
    "ANSIBrightCyanColor": "0.00000000 0.36470588 0.40784314",
    "ANSIBrightWhiteColor": "0.25882353 0.13333333 0.18431373",
    "BackgroundColor": "0.99607843 0.94901961 0.95686275",
    "TextColor": "0.25882353 0.13333333 0.18431373",
    "TextBoldColor": "0.25882353 0.13333333 0.18431373",
    "CursorColor": "0.25882353 0.13333333 0.18431373",
    "SelectionColor": "0.93725490 0.87058824 0.88235294"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Oxblood Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Oxblood Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
