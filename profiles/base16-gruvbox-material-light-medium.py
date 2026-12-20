#!/usr/bin/python3
# Gruvbox Material Light, Medium for macOS Terminal
# License: MIT
# Scheme author: Mayush Kumar (https://github.com/MayushKumar), sainnhe (https://github.com/sainnhe/gruvbox-material-vscode)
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
    "ANSIBlackColor": "0.94901961 0.89803922 0.73725490",
    "ANSIRedColor": "0.75686275 0.29019608 0.29019608",
    "ANSIGreenColor": "0.42352941 0.47058824 0.18039216",
    "ANSIYellowColor": "0.70588235 0.44313725 0.03529412",
    "ANSIBlueColor": "0.27058824 0.43921569 0.47843137",
    "ANSIMagentaColor": "0.58039216 0.36862745 0.50196078",
    "ANSICyanColor": "0.29803922 0.47843137 0.36470588",
    "ANSIWhiteColor": "0.23529412 0.21960784 0.21176471",
    "ANSIBrightBlackColor": "0.74117647 0.68235294 0.57647059",
    "ANSIBrightRedColor": "0.75686275 0.29019608 0.29019608",
    "ANSIBrightGreenColor": "0.42352941 0.47058824 0.18039216",
    "ANSIBrightYellowColor": "0.70588235 0.44313725 0.03529412",
    "ANSIBrightBlueColor": "0.27058824 0.43921569 0.47843137",
    "ANSIBrightMagentaColor": "0.58039216 0.36862745 0.50196078",
    "ANSIBrightCyanColor": "0.29803922 0.47843137 0.36470588",
    "ANSIBrightWhiteColor": "0.15686275 0.15686275 0.15686275",
    "BackgroundColor": "0.98431373 0.94509804 0.78039216",
    "TextColor": "0.39607843 0.27843137 0.20784314",
    "TextBoldColor": "0.39607843 0.27843137 0.20784314",
    "CursorColor": "0.39607843 0.27843137 0.20784314",
    "SelectionColor": "0.83529412 0.76862745 0.63137255"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Gruvbox Material Light, Medium"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Gruvbox Material Light, Medium.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
