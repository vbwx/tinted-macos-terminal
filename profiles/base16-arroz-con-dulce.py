#!/usr/bin/python3
# Arroz con Dulce for macOS Terminal
# License: MIT
# Scheme author: Richard Martinez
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
    "ANSIBlackColor": "0.96862745 0.92156863 0.82745098",
    "ANSIRedColor": "0.63137255 0.11372549 0.28235294",
    "ANSIGreenColor": "0.63529412 0.21960784 0.04705882",
    "ANSIYellowColor": "0.52156863 0.33333333 0.00000000",
    "ANSIBlueColor": "0.34901961 0.25098039 0.62745098",
    "ANSIMagentaColor": "0.54901961 0.12156863 0.40784314",
    "ANSICyanColor": "0.59607843 0.14901961 0.24313725",
    "ANSIWhiteColor": "0.19607843 0.10980392 0.07843137",
    "ANSIBrightBlackColor": "0.78431373 0.65490196 0.47843137",
    "ANSIBrightRedColor": "0.63137255 0.11372549 0.28235294",
    "ANSIBrightGreenColor": "0.63529412 0.21960784 0.04705882",
    "ANSIBrightYellowColor": "0.52156863 0.33333333 0.00000000",
    "ANSIBrightBlueColor": "0.34901961 0.25098039 0.62745098",
    "ANSIBrightMagentaColor": "0.54901961 0.12156863 0.40784314",
    "ANSIBrightCyanColor": "0.59607843 0.14901961 0.24313725",
    "ANSIBrightWhiteColor": "0.12941176 0.06666667 0.04313725",
    "BackgroundColor": "1.00000000 0.97254902 0.90588235",
    "TextColor": "0.29019608 0.17254902 0.12549020",
    "TextBoldColor": "0.29019608 0.17254902 0.12549020",
    "CursorColor": "0.29019608 0.17254902 0.12549020",
    "SelectionColor": "0.91764706 0.83921569 0.72156863"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Arroz con Dulce"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Arroz con Dulce.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
