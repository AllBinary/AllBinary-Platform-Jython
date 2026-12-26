# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2003 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class RTSGameStrings(object):
    instance = None

    def _init_fields(self):
        self.DRAG_TO_SPOT = "Please Drag"
        self.NOT_YOURS = "Not Yours"
        self.NEW_UNIT = "New Unit"
        self.NEW_WAYPOINT = "New Waypoint"
        self.BUILDING = "Building"
        self.UPGRADE = "Upgrading"
        self.DOWNGRADE = "Downgrading"
        self.NO_MONEY = "Not Enough Money"
        self.SPOT_TAKEN = "Spot Taken"
        self.BUILDING_COLLISION = "Building Collision"
        self.STRUCTURE_TO_CLOSE = "Building To Close"
        self.MAP_EDGE = "Map Edge"
        self.ROAD_COLLISION = "Road Collision"
        self.SELECT_BUILD_SPOT = "Select Build Spot"
        self.BUILD_ON_PATH = "Not On Path"
        self.DRAGGABLE = "Draggable"

    def __init__(self):
        RTSGameStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return RTSGameStrings.instance


def _RTSGameStrings_instance():
    return RTSGameStrings()

lazy_static(RTSGameStrings, "instance", _RTSGameStrings_instance)

