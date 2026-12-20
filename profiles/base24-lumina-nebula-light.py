#!/usr/bin/python3
# Lumina Nebula Light for macOS Terminal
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
    "ANSIBlackColor": "0.94901961 0.92941176 0.98431373",
    "ANSIRedColor": "0.57647059 0.13333333 0.13333333",
    "ANSIGreenColor": "0.00000000 0.46274510 0.31372549",
    "ANSIYellowColor": "0.58431373 0.35686275 0.00392157",
    "ANSIBlueColor": "0.24705882 0.34117647 0.46666667",
    "ANSIMagentaColor": "0.36470588 0.25098039 0.69411765",
    "ANSICyanColor": "0.00392157 0.43137255 0.56470588",
    "ANSIWhiteColor": "0.29019608 0.27058824 0.31764706",
    "ANSIBrightBlackColor": "0.83921569 0.81960784 0.87450980",
    "ANSIBrightRedColor": "0.42352941 0.14117647 0.12941176",
    "ANSIBrightGreenColor": "0.00000000 0.37254902 0.25098039",
    "ANSIBrightYellowColor": "0.47843137 0.29019608 0.00000000",
    "ANSIBrightBlueColor": "0.05490196 0.25490196 0.49803922",
    "ANSIBrightMagentaColor": "0.44705882 0.20784314 0.43137255",
    "ANSIBrightCyanColor": "0.00000000 0.34901961 0.45882353",
    "ANSIBrightWhiteColor": "0.17647059 0.17254902 0.27450980",
    "BackgroundColor": "0.97254902 0.95686275 1.00000000",
    "TextColor": "0.17647059 0.17254902 0.27450980",
    "TextBoldColor": "0.17647059 0.17254902 0.27450980",
    "CursorColor": "0.17647059 0.17254902 0.27450980",
    "SelectionColor": "0.90196078 0.88235294 0.93725490"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Nebula Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Nebula Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
