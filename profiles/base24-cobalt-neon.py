#!/usr/bin/python3
# Cobalt Neon for macOS Terminal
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
    "ANSIBlackColor": "0.07843137 0.14901961 0.18823529",
    "ANSIRedColor": "1.00000000 0.13725490 0.12549020",
    "ANSIGreenColor": "0.22745098 0.64705882 1.00000000",
    "ANSIYellowColor": "0.23529412 0.49019608 0.82352941",
    "ANSIBlueColor": "0.56078431 0.96078431 0.52549020",
    "ANSIMagentaColor": "0.47058824 0.10196078 0.62745098",
    "ANSICyanColor": "0.56078431 0.96078431 0.52549020",
    "ANSIWhiteColor": "0.72941176 0.27058824 0.69411765",
    "ANSIBrightBlackColor": "0.93333333 0.79215686 0.57254902",
    "ANSIBrightRedColor": "0.83137255 0.19215686 0.18039216",
    "ANSIBrightGreenColor": "0.56078431 0.96078431 0.52549020",
    "ANSIBrightYellowColor": "0.91372549 0.94117647 0.42745098",
    "ANSIBrightBlueColor": "0.23529412 0.49019608 0.82352941",
    "ANSIBrightMagentaColor": "0.50980392 0.18823529 0.65490196",
    "ANSIBrightCyanColor": "0.42352941 0.73725490 0.40392157",
    "ANSIBrightWhiteColor": "0.56078431 0.96078431 0.52549020",
    "BackgroundColor": "0.07843137 0.15686275 0.21960784",
    "TextColor": "0.80000000 0.44705882 0.65098039",
    "TextBoldColor": "0.80000000 0.44705882 0.65098039",
    "CursorColor": "0.80000000 0.44705882 0.65098039",
    "SelectionColor": "1.00000000 0.96470588 0.53333333"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Cobalt Neon"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Cobalt Neon.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
