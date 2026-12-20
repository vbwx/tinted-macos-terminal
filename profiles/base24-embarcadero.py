#!/usr/bin/python3
# Embarcadero for macOS Terminal
# License: MIT
# Scheme author: Thomas Leon Highbaugh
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
    "ANSIBlackColor": "0.26274510 0.27843137 0.29803922",
    "ANSIRedColor": "0.92941176 0.36470588 0.52549020",
    "ANSIGreenColor": "0.12549020 0.76078431 0.56470588",
    "ANSIYellowColor": "0.92156863 0.50980392 0.30196078",
    "ANSIBlueColor": "0.25098039 0.50196078 0.81568627",
    "ANSIMagentaColor": "0.62745098 0.43921569 0.81568627",
    "ANSICyanColor": "0.00784314 0.93725490 0.93725490",
    "ANSIWhiteColor": "0.85490196 0.85882353 0.85882353",
    "ANSIBrightBlackColor": "0.49803922 0.50980392 0.52156863",
    "ANSIBrightRedColor": "0.96078431 0.49019608 0.60392157",
    "ANSIBrightGreenColor": "0.62745098 0.81568627 0.62745098",
    "ANSIBrightYellowColor": "1.00000000 0.87843137 0.53725490",
    "ANSIBrightBlueColor": "0.50196078 0.69019608 0.94117647",
    "ANSIBrightMagentaColor": "0.75294118 0.56470588 0.94117647",
    "ANSIBrightCyanColor": "0.25098039 0.75294118 0.75294118",
    "ANSIBrightWhiteColor": "0.97254902 0.97254902 0.97254902",
    "BackgroundColor": "0.14509804 0.16470588 0.18431373",
    "TextColor": "0.73725490 0.74117647 0.75294118",
    "TextBoldColor": "0.73725490 0.74117647 0.75294118",
    "CursorColor": "0.73725490 0.74117647 0.75294118",
    "SelectionColor": "0.38039216 0.39607843 0.40784314"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Embarcadero"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Embarcadero.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
