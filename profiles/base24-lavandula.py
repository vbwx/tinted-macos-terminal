#!/usr/bin/python3
# Lavandula for macOS Terminal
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
    "ANSIBlackColor": "0.13725490 0.00000000 0.27058824",
    "ANSIRedColor": "0.48627451 0.08235294 0.14509804",
    "ANSIGreenColor": "0.20000000 0.49411765 0.43529412",
    "ANSIYellowColor": "0.55686275 0.52549020 0.87450980",
    "ANSIBlueColor": "0.30980392 0.29019608 0.49803922",
    "ANSIMagentaColor": "0.34901961 0.24705882 0.49411765",
    "ANSICyanColor": "0.34117647 0.46274510 0.49803922",
    "ANSIWhiteColor": "0.45098039 0.43137255 0.49019608",
    "ANSIBrightBlackColor": "0.27450980 0.23529412 0.32549020",
    "ANSIBrightRedColor": "0.87450980 0.31372549 0.40000000",
    "ANSIBrightGreenColor": "0.32156863 0.87843137 0.76862745",
    "ANSIBrightYellowColor": "0.87843137 0.76078431 0.52549020",
    "ANSIBrightBlueColor": "0.55686275 0.52549020 0.87450980",
    "ANSIBrightMagentaColor": "0.65098039 0.45882353 0.87450980",
    "ANSIBrightCyanColor": "0.60392157 0.82745098 0.87450980",
    "ANSIBrightWhiteColor": "0.54901961 0.56862745 0.98039216",
    "BackgroundColor": "0.01960784 0.00000000 0.07843137",
    "TextColor": "0.39215686 0.36470588 0.43529412",
    "TextBoldColor": "0.39215686 0.36470588 0.43529412",
    "CursorColor": "0.39215686 0.36470588 0.43529412",
    "SelectionColor": "0.21568627 0.17254902 0.27450980"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Lavandula"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Lavandula.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
