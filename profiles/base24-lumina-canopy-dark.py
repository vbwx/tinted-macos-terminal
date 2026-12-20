#!/usr/bin/python3
# Lumina Canopy Dark for macOS Terminal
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
    "ANSIBlackColor": "0.05882353 0.12549020 0.07843137",
    "ANSIRedColor": "0.83529412 0.43921569 0.40784314",
    "ANSIGreenColor": "0.60000000 0.81568627 0.64313725",
    "ANSIYellowColor": "0.81960784 0.80000000 0.65882353",
    "ANSIBlueColor": "0.60392157 0.79215686 0.94509804",
    "ANSIMagentaColor": "0.74901961 0.72156863 0.95294118",
    "ANSICyanColor": "0.52549020 0.81176471 0.84313725",
    "ANSIWhiteColor": "0.65882353 0.70980392 0.66666667",
    "ANSIBrightBlackColor": "0.13333333 0.20392157 0.15294118",
    "ANSIBrightRedColor": "0.88235294 0.57254902 0.54509804",
    "ANSIBrightGreenColor": "0.69803922 0.92156863 0.74117647",
    "ANSIBrightYellowColor": "0.95686275 0.90588235 0.57254902",
    "ANSIBrightBlueColor": "0.75294118 0.89019608 1.00000000",
    "ANSIBrightMagentaColor": "0.99215686 0.77254902 0.97254902",
    "ANSIBrightCyanColor": "0.62352941 0.91372549 0.94509804",
    "ANSIBrightWhiteColor": "0.84705882 0.89019608 0.83921569",
    "BackgroundColor": "0.04705882 0.10588235 0.06274510",
    "TextColor": "0.84705882 0.89019608 0.83921569",
    "TextBoldColor": "0.84705882 0.89019608 0.83921569",
    "CursorColor": "0.84705882 0.89019608 0.83921569",
    "SelectionColor": "0.09803922 0.16470588 0.11372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Canopy Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Canopy Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
