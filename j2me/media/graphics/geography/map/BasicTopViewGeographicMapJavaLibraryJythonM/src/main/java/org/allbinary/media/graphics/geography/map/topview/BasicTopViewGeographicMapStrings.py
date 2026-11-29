# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
#  
# By agreeing to this license you and any business entity you represent are 
# legally bound to the AllBinary Open License Version 1 legal agreement. 
#  
# You may obtain the AllBinary Open License Version 1 legal agreement from 
# AllBinary or the root directory of AllBinary's AllBinary Platform repository. 
#  
# Created By: Travis Berthelot 
#   
# Generated Code Do Not Modify
# package org.allbinary.media.graphics.geography.map.topview

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicTopViewGeographicMapStrings(object):
    instance = None

    def _init_fields(self):
        self.DEFAULT = "Default"
        self.OTHER = "Other"
        self.WALL = "Wall"
        self.OFF_MAP = "OffMap"
        self.FLOOR = "Floor"
        self.DOOR = "Door"
        self.STAIRS_UP = "StairsUp"
        self.STAIRS_DOWN = "StairsDown"

    def __init__(self):
        BasicTopViewGeographicMapStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicTopViewGeographicMapStrings.instance


def _BasicTopViewGeographicMapStrings_instance():
    return BasicTopViewGeographicMapStrings()

lazy_static(BasicTopViewGeographicMapStrings, "instance", _BasicTopViewGeographicMapStrings_instance)

