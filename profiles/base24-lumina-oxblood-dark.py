#!/usr/bin/python3
# Lumina Oxblood Dark for macOS Terminal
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
    "ANSIBlackColor": "0.14901961 0.07450980 0.10588235",
    "ANSIRedColor": "0.85882353 0.42352941 0.38823529",
    "ANSIGreenColor": "0.49019608 0.78039216 0.59215686",
    "ANSIYellowColor": "0.97647059 0.78431373 0.45882353",
    "ANSIBlueColor": "0.60392157 0.76470588 0.97254902",
    "ANSIMagentaColor": "0.74901961 0.71372549 0.97647059",
    "ANSICyanColor": "0.43529412 0.79215686 0.83137255",
    "ANSIWhiteColor": "0.74117647 0.67450980 0.69803922",
    "ANSIBrightBlackColor": "0.23137255 0.14901961 0.18039216",
    "ANSIBrightRedColor": "0.90588235 0.56078431 0.52549020",
    "ANSIBrightGreenColor": "0.61176471 0.87843137 0.69803922",
    "ANSIBrightYellowColor": "1.00000000 0.89411765 0.72156863",
    "ANSIBrightBlueColor": "0.76078431 0.86274510 1.00000000",
    "ANSIBrightMagentaColor": "0.94901961 0.83529412 1.00000000",
    "ANSIBrightCyanColor": "0.55294118 0.89411765 0.92941176",
    "ANSIBrightWhiteColor": "0.90980392 0.83921569 0.86274510",
    "BackgroundColor": "0.12549020 0.05882353 0.08627451",
    "TextColor": "0.90980392 0.83921569 0.86274510",
    "TextBoldColor": "0.90980392 0.83921569 0.86274510",
    "CursorColor": "0.90980392 0.83921569 0.86274510",
    "SelectionColor": "0.18823529 0.10980392 0.14117647"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Oxblood Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Oxblood Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
