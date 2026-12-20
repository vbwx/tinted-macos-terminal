#!/usr/bin/python3
# Helios for macOS Terminal
# License: MIT
# Scheme author: Alex Meyer (https://github.com/reyemxela)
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
    "ANSIBlackColor": "0.21960784 0.23529412 0.24313725",
    "ANSIRedColor": "0.84313725 0.14901961 0.21960784",
    "ANSIGreenColor": "0.53333333 0.72549020 0.17647059",
    "ANSIYellowColor": "0.94509804 0.61568627 0.10196078",
    "ANSIBlueColor": "0.11764706 0.54509804 0.67450980",
    "ANSIMagentaColor": "0.74509804 0.25882353 0.39215686",
    "ANSICyanColor": "0.10588235 0.64705882 0.58431373",
    "ANSIWhiteColor": "0.86666667 0.86666667 0.86666667",
    "ANSIBrightBlackColor": "0.43529412 0.45882353 0.47450980",
    "ANSIBrightRedColor": "0.84313725 0.14901961 0.21960784",
    "ANSIBrightGreenColor": "0.53333333 0.72549020 0.17647059",
    "ANSIBrightYellowColor": "0.94509804 0.61568627 0.10196078",
    "ANSIBrightBlueColor": "0.11764706 0.54509804 0.67450980",
    "ANSIBrightMagentaColor": "0.74509804 0.25882353 0.39215686",
    "ANSIBrightCyanColor": "0.10588235 0.64705882 0.58431373",
    "ANSIBrightWhiteColor": "0.89803922 0.89803922 0.89803922",
    "BackgroundColor": "0.11372549 0.12549020 0.12941176",
    "TextColor": "0.83529412 0.83529412 0.83529412",
    "TextBoldColor": "0.83529412 0.83529412 0.83529412",
    "CursorColor": "0.83529412 0.83529412 0.83529412",
    "SelectionColor": "0.32549020 0.34509804 0.35686275"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Helios"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Helios.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
