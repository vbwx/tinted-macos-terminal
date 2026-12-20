#!/usr/bin/python3
# Hopscotch for macOS Terminal
# License: MIT
# Scheme author: Jan T. Sott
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
    "ANSIBlackColor": "0.26274510 0.23137255 0.25882353",
    "ANSIRedColor": "0.86666667 0.27450980 0.29803922",
    "ANSIGreenColor": "0.56078431 0.75686275 0.24313725",
    "ANSIYellowColor": "0.99215686 0.80000000 0.34901961",
    "ANSIBlueColor": "0.07058824 0.56470588 0.74901961",
    "ANSIMagentaColor": "0.78431373 0.36862745 0.48627451",
    "ANSICyanColor": "0.07843137 0.60784314 0.57647059",
    "ANSIWhiteColor": "0.83529412 0.82745098 0.83529412",
    "ANSIBrightBlackColor": "0.47450980 0.45098039 0.47450980",
    "ANSIBrightRedColor": "0.86666667 0.27450980 0.29803922",
    "ANSIBrightGreenColor": "0.56078431 0.75686275 0.24313725",
    "ANSIBrightYellowColor": "0.99215686 0.80000000 0.34901961",
    "ANSIBrightBlueColor": "0.07058824 0.56470588 0.74901961",
    "ANSIBrightMagentaColor": "0.78431373 0.36862745 0.48627451",
    "ANSIBrightCyanColor": "0.07843137 0.60784314 0.57647059",
    "ANSIBrightWhiteColor": "1.00000000 1.00000000 1.00000000",
    "BackgroundColor": "0.19607843 0.16078431 0.19215686",
    "TextColor": "0.72549020 0.70980392 0.72156863",
    "TextBoldColor": "0.72549020 0.70980392 0.72156863",
    "CursorColor": "0.72549020 0.70980392 0.72156863",
    "SelectionColor": "0.36078431 0.32941176 0.35686275"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Hopscotch"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Hopscotch.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
