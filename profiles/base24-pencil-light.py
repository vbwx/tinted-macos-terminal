#!/usr/bin/python3
# Pencil Light for macOS Terminal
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
    "ANSIBlackColor": "0.12941176 0.12941176 0.12941176",
    "ANSIRedColor": "0.76470588 0.02745098 0.44313725",
    "ANSIGreenColor": "0.06274510 0.65490196 0.47058824",
    "ANSIYellowColor": "0.12549020 0.73333333 0.98823529",
    "ANSIBlueColor": "0.00000000 0.55686275 0.76862745",
    "ANSIMagentaColor": "0.32156863 0.23529412 0.47450980",
    "ANSICyanColor": "0.12549020 0.64705882 0.72941176",
    "ANSIWhiteColor": "0.85098039 0.85098039 0.85098039",
    "ANSIBrightBlackColor": "0.40392157 0.40392157 0.40392157",
    "ANSIBrightRedColor": "0.98431373 0.00000000 0.47843137",
    "ANSIBrightGreenColor": "0.37254902 0.84313725 0.68627451",
    "ANSIBrightYellowColor": "0.95294118 0.89411765 0.18823529",
    "ANSIBrightBlueColor": "0.12549020 0.73333333 0.98823529",
    "ANSIBrightMagentaColor": "0.40784314 0.33333333 0.87058824",
    "ANSIBrightCyanColor": "0.30980392 0.72156863 0.80000000",
    "ANSIBrightWhiteColor": "0.12941176 0.12941176 0.12941176",
    "BackgroundColor": "0.94509804 0.94509804 0.94509804",
    "TextColor": "0.70196078 0.70196078 0.70196078",
    "TextBoldColor": "0.70196078 0.70196078 0.70196078",
    "CursorColor": "0.70196078 0.70196078 0.70196078",
    "SelectionColor": "0.25882353 0.25882353 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Pencil Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Pencil Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
