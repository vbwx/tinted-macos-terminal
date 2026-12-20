#!/usr/bin/python3
# Lumina Polaire Light for macOS Terminal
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
    "ANSIBlackColor": "0.90588235 0.95294118 0.96078431",
    "ANSIRedColor": "0.53333333 0.13725490 0.13333333",
    "ANSIGreenColor": "0.19607843 0.46274510 0.27058824",
    "ANSIYellowColor": "0.58823529 0.35294118 0.10980392",
    "ANSIBlueColor": "0.24313725 0.32549020 0.44705882",
    "ANSIMagentaColor": "0.40392157 0.32941176 0.73333333",
    "ANSICyanColor": "0.02352941 0.40392157 0.48627451",
    "ANSIWhiteColor": "0.25098039 0.29019608 0.29411765",
    "ANSIBrightBlackColor": "0.79607843 0.84313725 0.85098039",
    "ANSIBrightRedColor": "0.38823529 0.13333333 0.12156863",
    "ANSIBrightGreenColor": "0.12156863 0.38039216 0.20000000",
    "ANSIBrightYellowColor": "0.49803922 0.27843137 0.00000000",
    "ANSIBrightBlueColor": "0.09019608 0.24313725 0.46274510",
    "ANSIBrightMagentaColor": "0.44705882 0.22745098 0.43137255",
    "ANSIBrightCyanColor": "0.00000000 0.32156863 0.39215686",
    "ANSIBrightWhiteColor": "0.09019608 0.19607843 0.24705882",
    "BackgroundColor": "0.94117647 0.97647059 0.98039216",
    "TextColor": "0.09019608 0.19607843 0.24705882",
    "TextBoldColor": "0.09019608 0.19607843 0.24705882",
    "CursorColor": "0.09019608 0.19607843 0.24705882",
    "SelectionColor": "0.85882353 0.90980392 0.91372549"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Polaire Light"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Polaire Light.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
