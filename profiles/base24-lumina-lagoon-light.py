#!/usr/bin/python3
# Lumina Lagoon Light for macOS Terminal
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
    "ANSIBlackColor": "0.88235294 0.95686275 0.95686275",
    "ANSIRedColor": "0.56078431 0.12941176 0.12941176",
    "ANSIGreenColor": "0.18039216 0.38039216 0.27843137",
    "ANSIYellowColor": "0.63137255 0.37647059 0.05098039",
    "ANSIBlueColor": "0.09411765 0.36078431 0.66274510",
    "ANSIMagentaColor": "0.44313725 0.32549020 0.70980392",
    "ANSICyanColor": "0.00000000 0.43137255 0.44313725",
    "ANSIWhiteColor": "0.21960784 0.29803922 0.29803922",
    "ANSIBrightBlackColor": "0.77254902 0.84705882 0.84705882",
    "ANSIBrightRedColor": "0.40784314 0.13333333 0.12549020",
    "ANSIBrightGreenColor": "0.00000000 0.31372549 0.19215686",
    "ANSIBrightYellowColor": "0.52941176 0.30588235 0.00000000",
    "ANSIBrightBlueColor": "0.08235294 0.28627451 0.52549020",
    "ANSIBrightMagentaColor": "0.44705882 0.21176471 0.43137255",
    "ANSIBrightCyanColor": "0.00000000 0.34509804 0.35686275",
    "ANSIBrightWhiteColor": "0.04313725 0.19607843 0.23137255",
    "BackgroundColor": "0.91372549 0.98039216 0.98039216",
    "TextColor": "0.04313725 0.19607843 0.23137255",
    "TextBoldColor": "0.04313725 0.19607843 0.23137255",
    "CursorColor": "0.04313725 0.19607843 0.23137255",
    "SelectionColor": "0.83529412 0.90980392 0.90980392"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Lagoon Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Lagoon Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
