#!/bin/bash

# Clear screen
clear

# Clear Integration folder
rm -f -r Integration/*

# Create links to all files and folders in naev repository
cd ../030-NAEV-Vanilla/naev-v0.8.2+dev-lin64
for filename in *
do
	ln -s ../../030-NAEV-Vanilla/naev-v0.8.2+dev-lin64/$filename ../../020-Dev/Integration/$filename
done
cd ../../020-Dev/

# Use datapath.lua to use local NAEV-data folder
rm Integration/datapath.lua
echo "datapath=\"../appdata-NAEV\"" > Integration/datapath.lua

# Actually launch NAEV in SoC-lin64 configuration
#   As of 2020-11-11, --devmode is mandatory to avoid return of issue #1087
cd Integration
DRI_PRIME=1 ./naev --devmode --datapath ../appdata-NAEV
cd ..

# Pause
read -n 1 -p "Press a key to continue" mainmenuinput
echo
echo

# Clear Integration folder
rm -f -r Integration/*
