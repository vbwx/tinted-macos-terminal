#!/usr/bin/python3
# Atelier Sulphurpool for macOS Terminal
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
    "ANSIBlackColor": "0.12549020 0.15294118 0.27450980",
    "ANSIRedColor": "0.78823529 0.28627451 0.13333333",
    "ANSIGreenColor": "0.67450980 0.59215686 0.22352941",
    "ANSIYellowColor": "0.53725490 0.55686275 0.64313725",
    "ANSIBlueColor": "0.23921569 0.56078431 0.81960784",
    "ANSIMagentaColor": "0.40000000 0.47450980 0.80000000",
    "ANSICyanColor": "0.13333333 0.63529412 0.78823529",
    "ANSIWhiteColor": "0.59215686 0.61568627 0.70588235",
    "ANSIBrightBlackColor": "0.46274510 0.49019608 0.61176471",
    "ANSIBrightRedColor": "0.78039216 0.41960784 0.16078431",
    "ANSIBrightGreenColor": "0.16078431 0.19607843 0.33725490",
    "ANSIBrightYellowColor": "0.36862745 0.40000000 0.52941176",
    "ANSIBrightBlueColor": "0.53725490 0.55686275 0.64313725",
    "ANSIBrightMagentaColor": "0.87450980 0.88627451 0.94509804",
    "ANSIBrightCyanColor": "0.61176471 0.38823529 0.47843137",
    "ANSIBrightWhiteColor": "0.96078431 0.96862745 1.00000000",
    "BackgroundColor": "0.12549020 0.15294118 0.27450980",
    "TextColor": "0.54901961 0.57254902 0.67450980",
    "TextBoldColor": "0.54901961 0.57254902 0.67450980",
    "CursorColor": "0.54901961 0.57254902 0.67450980",
    "SelectionColor": "0.41960784 0.45098039 0.58039216"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Atelier Sulphurpool"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Atelier Sulphurpool.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
