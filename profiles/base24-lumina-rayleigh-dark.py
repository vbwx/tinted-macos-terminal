#!/usr/bin/python3
# Lumina Rayleigh Dark for macOS Terminal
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
    "ANSIBlackColor": "0.04313725 0.13333333 0.21568627",
    "ANSIRedColor": "0.85098039 0.42745098 0.39607843",
    "ANSIGreenColor": "0.58823529 0.82352941 0.63529412",
    "ANSIYellowColor": "0.94509804 0.80000000 0.47450980",
    "ANSIBlueColor": "0.43529412 0.76470588 1.00000000",
    "ANSIMagentaColor": "0.74901961 0.61960784 0.94509804",
    "ANSICyanColor": "0.68627451 0.87058824 0.90196078",
    "ANSIWhiteColor": "0.63529412 0.70196078 0.77254902",
    "ANSIBrightBlackColor": "0.12156863 0.21176471 0.30196078",
    "ANSIBrightRedColor": "0.89803922 0.56470588 0.53333333",
    "ANSIBrightGreenColor": "0.68235294 0.92941176 0.73333333",
    "ANSIBrightYellowColor": "1.00000000 0.89803922 0.67843137",
    "ANSIBrightBlueColor": "0.66666667 0.85490196 1.00000000",
    "ANSIBrightMagentaColor": "1.00000000 0.76470588 0.87843137",
    "ANSIBrightCyanColor": "0.71372549 0.95686275 1.00000000",
    "ANSIBrightWhiteColor": "0.83137255 0.87450980 0.92156863",
    "BackgroundColor": "0.03529412 0.11372549 0.18823529",
    "TextColor": "0.83137255 0.87450980 0.92156863",
    "TextBoldColor": "0.83137255 0.87450980 0.92156863",
    "CursorColor": "0.83137255 0.87450980 0.92156863",
    "SelectionColor": "0.08235294 0.17254902 0.25882353"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lumina Rayleigh Dark"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lumina Rayleigh Dark.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
