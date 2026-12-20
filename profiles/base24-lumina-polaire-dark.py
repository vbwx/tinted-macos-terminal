#!/usr/bin/python3
# Lumina Polaire Dark for macOS Terminal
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
    "ANSIBlackColor": "0.07058824 0.12156863 0.15294118",
    "ANSIRedColor": "0.80392157 0.46666667 0.43529412",
    "ANSIGreenColor": "0.66274510 0.83921569 0.69411765",
    "ANSIYellowColor": "0.88627451 0.77647059 0.50980392",
    "ANSIBlueColor": "0.68235294 0.80000000 0.94901961",
    "ANSIMagentaColor": "0.74901961 0.72941176 0.96862745",
    "ANSICyanColor": "0.54901961 0.85098039 0.95686275",
    "ANSIWhiteColor": "0.66274510 0.70196078 0.72549020",
    "ANSIBrightBlackColor": "0.14509804 0.19607843 0.23137255",
    "ANSIBrightRedColor": "0.86274510 0.59215686 0.56078431",
    "ANSIBrightGreenColor": "0.76078431 0.94509804 0.79215686",
    "ANSIBrightYellowColor": "0.99215686 0.87843137 0.60000000",
    "ANSIBrightBlueColor": "0.81960784 0.89803922 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.82745098 0.98039216",
    "ANSIBrightCyanColor": "0.76078431 0.93725490 1.00000000",
    "ANSIBrightWhiteColor": "0.84313725 0.88235294 0.90980392",
    "BackgroundColor": "0.05882353 0.10196078 0.12941176",
    "TextColor": "0.84313725 0.88235294 0.90980392",
    "TextBoldColor": "0.84313725 0.88235294 0.90980392",
    "CursorColor": "0.84313725 0.88235294 0.90980392",
    "SelectionColor": "0.10980392 0.15686275 0.19215686"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Polaire Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Polaire Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
