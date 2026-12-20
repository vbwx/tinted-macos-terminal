#!/usr/bin/python3
# Lumina Dusk Light for macOS Terminal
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
    "ANSIBlackColor": "0.94117647 0.92549020 0.98039216",
    "ANSIRedColor": "0.52941176 0.14117647 0.13725490",
    "ANSIGreenColor": "0.20784314 0.45882353 0.27058824",
    "ANSIYellowColor": "0.61960784 0.38039216 0.10588235",
    "ANSIBlueColor": "0.19215686 0.38823529 0.67843137",
    "ANSIMagentaColor": "0.48235294 0.27450980 0.64313725",
    "ANSICyanColor": "0.00000000 0.44313725 0.52156863",
    "ANSIWhiteColor": "0.28627451 0.27058824 0.32156863",
    "ANSIBrightBlackColor": "0.83137255 0.81568627 0.87058824",
    "ANSIBrightRedColor": "0.38431373 0.13725490 0.12549020",
    "ANSIBrightGreenColor": "0.12941176 0.37647059 0.20000000",
    "ANSIBrightYellowColor": "0.52156863 0.30588235 0.02745098",
    "ANSIBrightBlueColor": "0.16862745 0.31372549 0.53333333",
    "ANSIBrightMagentaColor": "0.44313725 0.22745098 0.42352941",
    "ANSIBrightCyanColor": "0.00000000 0.35686275 0.42352941",
    "ANSIBrightWhiteColor": "0.18039216 0.16078431 0.27058824",
    "BackgroundColor": "0.96470588 0.95294118 0.99607843",
    "TextColor": "0.18039216 0.16078431 0.27058824",
    "TextBoldColor": "0.18039216 0.16078431 0.27058824",
    "CursorColor": "0.18039216 0.16078431 0.27058824",
    "SelectionColor": "0.89411765 0.87843137 0.93725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Dusk Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Dusk Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
