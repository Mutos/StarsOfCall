#!python
# -*- coding: utf-8 -*-

'''=======================================================================

Universe modifying tool for Naev 0.8 : divide assets presence by 2.0

It reads the XML files in ./dat/assets and outputs modified
files into a new folder ./dat/assets-[strDirModifier].

Run this script from anywhere after linking the Naev data folder into the
script folder's ./dat folder.

Example usage:
	~/NAEVrootDir/utils/modif: ln -s ../../dat ./dat
	~/NAEVrootDir/utils/modif: python3 modif-assetsDividePresence.py

======================================================================='''

# Copyright © 2012 Tim Pederick.
#
# Version 0.008
#   Modified by Benoît 'Mutos' ROBIN, 01/04/2020
#    - Python indentation using tabulations
#    - SVG indentation using tabulations
#    - Graphics attributes for better map readability
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <http://www.gnu.org/licenses/>.

# Python 2 compatibility
from __future__ import division, print_function, unicode_literals

# Standard library imports.
from datetime import date
import sys
import os
import platform

# Local imports.
from naevdata import SSystem, Asset
from dataloader import datafiles

# Debugger
import logging

# Defines the new folders into which data is output
strDirModifier   = "modif-DividePresence"
if (platform.system()=="Windows") :
    strPathSeparator = "\\"
else:
    strPathSeparator = "/"

def modifAsset(
	assetfile,
	asset
):
	# Write beginning of function
	sys.stderr.write("\t\t\t\tBegin modifAsset\n")

	# Write assetfile argument to stderr and create file
	sys.stderr.write("\t\t\t\t\tassetfile = " + format(assetfile) + "\n")
	assetdir = assetfile[:assetfile.rindex(strPathSeparator)] + '-' + strDirModifier
	sys.stderr.write("\t\t\t\t\t\tassetdir = " + format(assetdir) + "\n")
	if (os.path.isdir(assetdir)):
		sys.stderr.write("\t\t\t\t\t\tassetdir already exists\n")
	else:
		sys.stderr.write("\t\t\t\t\t\tassetdir must be created\n")
		os.makedirs(assetdir)
	assetnewfile = assetfile[:assetfile.rindex(strPathSeparator)] + '-' + strDirModifier + assetfile[assetfile.rindex(strPathSeparator):]
	sys.stderr.write("\t\t\t\t\t\tassetnewfile = " + format(assetnewfile) + "\n")
	f = open(assetnewfile, "w")
	print('<?xml version="1.0" encoding="UTF-8"?>',file=f)

	# write the spob tag with name
	sys.stderr.write("\t\t\t\t\tasset\n")
	sys.stderr.write("\t\t\t\t\t\tname          = " + format(asset.name) + "\n")
	print("<asset name=\"" + asset.name + "\">",file=f)

	if asset.virtual:
		sys.stderr.write("\t\t\t\t\t\tAsset is VIRTUAL : no position tag\n")
		print("<virtual/>",file=f)
	else:
		sys.stderr.write("\t\t\t\t\t\tpos           = (" + format(asset.pos.x) + ", " + format(asset.pos.y) + ")\n")
		print(' <pos>\n  <x>' + format(asset.pos.x) + '</x>\n  <y>' + format(asset.pos.y) + '</y>\n </pos>',file=f)	
	
		sys.stderr.write("\t\t\t\t\t\tGFX\n")
		if (asset.gfx=={}):
			sys.stderr.write("\t\t\t\t\t\t\tNo GFX\n")
		else:
			print(' <GFX>',file=f)
			sys.stderr.write("\t\t\t\t\t\t\tspace          = " + format(asset.gfx['space']) + "\n")
			print('  <space>' + format(asset.gfx['space']) +  '</space>',file=f)
			sys.stderr.write("\t\t\t\t\t\t\texterior       = " + format(asset.gfx['exterior']) + "\n")
			print('  <exterior>' + format(asset.gfx['exterior']) +  '</exterior>',file=f)
			print(' </GFX>',file=f)

	if (asset.presence.faction==None):
		sys.stderr.write("\t\t\t\t\t\t\tNo presence on asset\n")
	else:
		sys.stderr.write("\t\t\t\t\t\t\tpresence\n")
		print(' <presence>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\t\tfaction = " + format(asset.presence.faction) + "\n")
		print('  <faction>' + format(asset.presence.faction) +  '</faction>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\t\tvalue   = " + format(asset.presence.value) + "\n")
		sys.stderr.write("\t\t\t\t\t\t\t\tvalue/2 = " + format(asset.presence.value/2) + "\n")
		print('  <value>' + format(asset.presence.value/2) +  '</value>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\t\trange   = " + format(asset.presence.range) + "\n")
		print('  <range>' + format(asset.presence.range) +  '</range>',file=f)
		print(' </presence>',file=f)

	if asset.virtual:
		sys.stderr.write("\t\t\t\t\t\tAsset is VIRTUAL : no general tag\n")
	else:
		print(' <general>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\tclass      = " + format(asset.world_class) + "\n")
		print('  <class>' + format(asset.world_class) +  '</class>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\tpopulation = " + format(asset.population) + "\n")
		print('  <population>' + format(asset.population) +  '</population>',file=f)
		sys.stderr.write("\t\t\t\t\t\t\thide       = " + format(asset.hide) + "\n")
		print('  <hide>' + format(asset.hide) +  '</hide>',file=f)
		if (asset.services.land==None):
			sys.stderr.write("\t\t\t\t\t\t\tNo landing\n")
			print('  <services/>',file=f)
		else:
			sys.stderr.write("\t\t\t\t\t\t\tLanding possible\n")
			print('  <services>',file=f)
			print('   <land/>',file=f)
			if (asset.services.bar!=None):
				sys.stderr.write("\t\t\t\t\t\t\t\tBar\n")
				print('   <bar/>',file=f)
			if (asset.services.missions):
				sys.stderr.write("\t\t\t\t\t\t\t\tMissions\n")
				print('   <missions/>',file=f)
			if (asset.services.outfits):
				sys.stderr.write("\t\t\t\t\t\t\t\tOutfits\n")
				print('   <outfits/>',file=f)
			if (asset.services.refuel):
				sys.stderr.write("\t\t\t\t\t\t\t\tRefuel\n")
				print('   <refuel/>',file=f)
			if (asset.services.shipyard):
				sys.stderr.write("\t\t\t\t\t\t\t\tShipyard\n")
				print('   <shipyard/>',file=f)
			if (asset.services.commodities):
				sys.stderr.write("\t\t\t\t\t\t\t\tCommodities " + format(asset.services.commodities) + "\n")
				print('   <commodity/>',file=f)
			if (asset.services.blackmarket):
				sys.stderr.write("\t\t\t\t\t\t\t\tBlackmarket\n")
				print('   <blackmarket/>',file=f)
			print('  </services>',file=f)
			if (asset.services.commodities==None):
				sys.stderr.write("\t\t\t\t\t\t\tNo commodities\n")
				print('  <commodities/>',file=f)
			else:
				sys.stderr.write("\t\t\t\t\t\t\tCommodities\n")
				print('  <commodities>',file=f)
				for commodity in asset.services.commodities:
					sys.stderr.write("\t\t\t\t\t\t\t\t" + format(commodity) + "\n")
					print('   <commodity>' + format(commodity) + '</commodity>',file=f)
				print('  </commodities>',file=f)
			sys.stderr.write("\t\t\t\t\t\t\tDescription = \"" + format(asset.description) + "\"\n")
			print('  <description>' + format(asset.description) + '</description>',file=f)
			if (asset.services.bar==None):
				sys.stderr.write("\t\t\t\t\t\t\tNo bar text\n")
			else:
				sys.stderr.write("\t\t\t\t\t\t\tBar = \"" + format(asset.services.bar) + "\"\n")
				print('  <bar>' + format(asset.services.bar) + '</bar>',file=f)
		print(' </general>',file=f)

	if asset.virtual:
		sys.stderr.write("\t\t\t\t\t\tAsset is VIRTUAL : no tech tag\n")
	else:
		if (asset.services.land==None):
			sys.stderr.write("\t\t\t\t\t\t\tNo landing ==> No tech\n")
		else:
			sys.stderr.write("\t\t\t\t\t\t\tTechs\n")
			print(' <tech>',file=f)
			for tech in asset.techs:
				sys.stderr.write("\t\t\t\t\t\t\t\t" + format(tech) + "\n")
				print('  <item>' + format(tech) + '</item>',file=f)
			print(' </tech>',file=f)

	# Close the file XML
	print('</asset>',file=f)
	f.close()

	# Write end of function
	sys.stderr.write("\t\t\t\tEnd   modifAsset\n")

def main():
	'''=======================================================================

	Data files are assumed to be in ./dat/ssys/, relative to the current path.

	======================================================================='''
	sys.stderr.write("Begin\n\n")
	# Local variables
	naevRoot = '.'
	logging.basicConfig(level=logging.DEBUG)
	ssystems = []
	assets   = []
	
	print("\tTotal arguments :", len(sys.argv), file=sys.stderr)
	print("\tScript name     :", sys.argv[0], file=sys.stderr)
	print("\tArguments       :", sys.argv[1:], "\n", file=sys.stderr)

	if len(sys.argv) == 2 :
		naevRoot = sys.argv[1]

	print("\tnaevRoot        :", naevRoot, "\n\n", file=sys.stderr)

	sys.stderr.write("\tLoading assets\n")
	sys.stderr.write("\t\tBegin loading\n")
	for assetfile in datafiles('Assets', naevRoot):
		# Parse each XML file into a Asset object.
		try:
			assets.append(Asset(assetfile))
		except:
			print("Choked on '{}'".format(assetfile), file=sys.stderr)
			raise
		sys.stderr.write("\t\t\tLoading " + format(assetfile) + "\n")
		
		# Actually modify the assets
		modifAsset(assetfile, assets[len(assets)-1])
		
	sys.stderr.write("\t\t" + str(len(assets)) + " assets loaded\n")
	sys.stderr.write("End\n\n")

if __name__ == '__main__':
	main()
