#!/usr/bin/python3
# Later This Evening for macOS Terminal
# License: MIT
# Scheme author: FredHappyface (https://github.com/fredHappyface)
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
    "ANSIBlackColor": "0.19215686 0.19215686 0.19215686",
    "ANSIRedColor": "0.82745098 0.35294118 0.37254902",
    "ANSIGreenColor": "0.68627451 0.72941176 0.40000000",
    "ANSIYellowColor": "0.89803922 0.82352941 0.53725490",
    "ANSIBlueColor": "0.62745098 0.72549020 0.83529412",
    "ANSIMagentaColor": "0.74901961 0.57254902 0.83529412",
    "ANSICyanColor": "0.56862745 0.74509804 0.71372549",
    "ANSIWhiteColor": "0.74901961 0.74901961 0.74901961",
    "ANSIBrightBlackColor": "0.43529412 0.43529412 0.43529412",
    "ANSIBrightRedColor": "0.82745098 0.13333333 0.18039216",
    "ANSIBrightGreenColor": "0.66666667 0.73333333 0.22352941",
    "ANSIBrightYellowColor": "0.89411765 0.74117647 0.22352941",
    "ANSIBrightBlueColor": "0.39607843 0.60000000 0.83529412",
    "ANSIBrightMagentaColor": "0.66666667 0.32156863 0.83529412",
    "ANSIBrightCyanColor": "0.37254902 0.74901961 0.67843137",
    "ANSIBrightWhiteColor": "0.85098039 0.85098039 0.85098039",
    "BackgroundColor": "0.12941176 0.12941176 0.12941176",
    "TextColor": "0.65098039 0.65098039 0.65098039",
    "TextBoldColor": "0.65098039 0.65098039 0.65098039",
    "CursorColor": "0.65098039 0.65098039 0.65098039",
    "SelectionColor": "0.30980392 0.30980392 0.30980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Later This Evening"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Later This Evening.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
