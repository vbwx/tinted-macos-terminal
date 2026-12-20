#!/usr/bin/python3
# Sequoia Retro Dark for macOS Terminal
# License: MIT
# Scheme author: Micheal Andreuzza (https://michaelandreuzza.com/)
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
    "ANSIBlackColor": "0.06666667 0.07058824 0.08627451",
    "ANSIRedColor": "0.50980392 0.62352941 0.65490196",
    "ANSIGreenColor": "0.39215686 0.56078431 0.40784314",
    "ANSIYellowColor": "0.85490196 0.40392157 0.29411765",
    "ANSIBlueColor": "0.36078431 0.52941176 0.64313725",
    "ANSIMagentaColor": "0.85490196 0.40392157 0.29411765",
    "ANSICyanColor": "0.63529412 0.49411765 0.34117647",
    "ANSIWhiteColor": "0.52549020 0.52549020 0.56470588",
    "ANSIBrightBlackColor": "0.26274510 0.26666667 0.30196078",
    "ANSIBrightRedColor": "0.50980392 0.62352941 0.65490196",
    "ANSIBrightGreenColor": "0.39215686 0.56078431 0.40784314",
    "ANSIBrightYellowColor": "0.85490196 0.40392157 0.29411765",
    "ANSIBrightBlueColor": "0.36078431 0.52941176 0.64313725",
    "ANSIBrightMagentaColor": "0.85490196 0.40392157 0.29411765",
    "ANSIBrightCyanColor": "0.63529412 0.49411765 0.34117647",
    "ANSIBrightWhiteColor": "0.05882353 0.06274510 0.07843137",
    "BackgroundColor": "0.05882353 0.06274510 0.07843137",
    "TextColor": "0.52549020 0.52549020 0.56470588",
    "TextBoldColor": "0.52549020 0.52549020 0.56470588",
    "CursorColor": "0.52549020 0.52549020 0.56470588",
    "SelectionColor": "0.06666667 0.07058824 0.08627451"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Sequoia Retro Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Sequoia Retro Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
