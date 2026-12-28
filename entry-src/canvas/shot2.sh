#!/bin/zsh
# usage: shot.sh name w h
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$C" --headless=new --disable-gpu --hide-scrollbars --user-data-dir=$PWD/.chrome-$1 --force-device-scale-factor=2 --window-size=$2,$3 --virtual-time-budget=6000 --screenshot=$PWD/$1@2x.png file://$PWD/$1.preview.html >/dev/null 2>&1; 
