#!/usr/bin/python3
# Lumina Parchment Dark for macOS Terminal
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
    "ANSIBlackColor": "0.18823529 0.14901961 0.09803922",
    "ANSIRedColor": "0.83137255 0.44313725 0.41176471",
    "ANSIGreenColor": "0.57254902 0.82745098 0.72549020",
    "ANSIYellowColor": "0.87843137 0.72941176 0.41568627",
    "ANSIBlueColor": "0.59215686 0.74117647 0.95686275",
    "ANSIMagentaColor": "0.73725490 0.70980392 0.93333333",
    "ANSICyanColor": "0.52156863 0.79607843 0.82745098",
    "ANSIWhiteColor": "0.72156863 0.69019608 0.65098039",
    "ANSIBrightBlackColor": "0.26666667 0.22745098 0.17647059",
    "ANSIBrightRedColor": "0.88235294 0.57647059 0.54509804",
    "ANSIBrightGreenColor": "0.66666667 0.93333333 0.82352941",
    "ANSIBrightYellowColor": "0.98039216 0.83137255 0.51764706",
    "ANSIBrightBlueColor": "0.73333333 0.84313725 1.00000000",
    "ANSIBrightMagentaColor": "0.92549020 0.74509804 0.95294118",
    "ANSIBrightCyanColor": "0.61960784 0.89803922 0.93333333",
    "ANSIBrightWhiteColor": "0.93725490 0.89803922 0.81568627",
    "BackgroundColor": "0.16470588 0.12941176 0.08627451",
    "TextColor": "0.93725490 0.89803922 0.81568627",
    "TextBoldColor": "0.93725490 0.89803922 0.81568627",
    "CursorColor": "0.93725490 0.89803922 0.81568627",
    "SelectionColor": "0.22745098 0.18823529 0.13725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Parchment Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Parchment Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
