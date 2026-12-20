#!/usr/bin/python3
# Flat for macOS Terminal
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
    "ANSIBlackColor": "0.11372549 0.15686275 0.27058824",
    "ANSIRedColor": "0.65882353 0.13725490 0.12549020",
    "ANSIGreenColor": "0.17647059 0.58039216 0.25098039",
    "ANSIYellowColor": "0.23529412 0.49019608 0.82352941",
    "ANSIBlueColor": "0.19215686 0.40392157 0.67450980",
    "ANSIMagentaColor": "0.47058824 0.10196078 0.62745098",
    "ANSICyanColor": "0.17254902 0.57647059 0.43921569",
    "ANSIWhiteColor": "0.69019608 0.71372549 0.72941176",
    "ANSIBrightBlackColor": "0.26666667 0.30588235 0.35686275",
    "ANSIBrightRedColor": "0.83137255 0.19215686 0.18039216",
    "ANSIBrightGreenColor": "0.19607843 0.64705882 0.28235294",
    "ANSIBrightYellowColor": "0.89803922 0.74509804 0.04705882",
    "ANSIBrightBlueColor": "0.23529412 0.49019608 0.82352941",
    "ANSIBrightMagentaColor": "0.50980392 0.18823529 0.65490196",
    "ANSIBrightCyanColor": "0.20784314 0.70196078 0.52941176",
    "ANSIBrightWhiteColor": "0.90588235 0.92549020 0.92941176",
    "BackgroundColor": "0.03137255 0.15686275 0.27058824",
    "TextColor": "0.54901961 0.57647059 0.60392157",
    "TextBoldColor": "0.54901961 0.57647059 0.60392157",
    "CursorColor": "0.54901961 0.57647059 0.60392157",
    "SelectionColor": "0.18039216 0.18039216 0.27058824"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Flat"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Flat.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
