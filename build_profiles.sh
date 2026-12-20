#!/bin/bash

if [[ -n $1 ]]; then
    if [[ $1 != *.terminal ]]; then
        echo "$1: invalid argument" >&2
        exit 2
    elif [[ ! -f $1 ]]; then
        echo "$1: no such file" >&2
        exit 1
    fi
else
    tinted-builder-rust build .
fi

for p in profiles/*.py; do
    echo "${p#*/}"
    python3 "$p" ${1:+"$1"}
done
