#!/usr/bin/env bash

if [ $# -ne 1 ]; then
    echo "No arguments were passed or they were passed incorrectly. Ensure you surrond commit message with quotation marks."
    exit 1
fi

rm -rf public # so you can rebuild the posts
hugo
git add .
git commit -m "$1"
git push

