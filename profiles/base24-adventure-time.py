#!/usr/bin/python3
# Adventure Time for macOS Terminal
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
    "ANSIBlackColor": "0.01960784 0.01568627 0.01568627",
    "ANSIRedColor": "0.73725490 0.00000000 0.07450980",
    "ANSIGreenColor": "0.28627451 0.69411765 0.09019608",
    "ANSIYellowColor": "0.09411765 0.58823529 0.77647059",
    "ANSIBlueColor": "0.05882353 0.28627451 0.77647059",
    "ANSIMagentaColor": "0.40000000 0.34901961 0.57254902",
    "ANSICyanColor": "0.43529412 0.64313725 0.59215686",
    "ANSIWhiteColor": "0.97254902 0.85882353 0.75294118",
    "ANSIBrightBlackColor": "0.47058824 0.57647059 0.74901961",
    "ANSIBrightRedColor": "0.98823529 0.36862745 0.34901961",
    "ANSIBrightGreenColor": "0.61568627 1.00000000 0.43137255",
    "ANSIBrightYellowColor": "0.93725490 0.75686275 0.10196078",
    "ANSIBrightBlueColor": "0.09411765 0.58823529 0.77647059",
    "ANSIBrightMagentaColor": "0.60392157 0.34901961 0.32156863",
    "ANSIBrightCyanColor": "0.78431373 0.97647059 0.95294118",
    "ANSIBrightWhiteColor": "0.96078431 0.95686275 0.98431373",
    "BackgroundColor": "0.11764706 0.10980392 0.26666667",
    "TextColor": "0.80392157 0.76470588 0.74901961",
    "TextBoldColor": "0.80392157 0.76470588 0.74901961",
    "CursorColor": "0.80392157 0.76470588 0.74901961",
    "SelectionColor": "0.30588235 0.48235294 0.74901961"
}

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(template_path, "Basic.terminal")
with open(path, "rb") as f:
    profile = plistlib.load(f)

profile["name"] = "Adventure Time"
for key in colors:
    profile[key] = color_plist(colors[key])

with open(os.path.join(profile_path, "Adventure Time.terminal"), "wb") as f:
    plistlib.dump(profile, f, fmt=plistlib.FMT_XML)

# vim:ft=python
