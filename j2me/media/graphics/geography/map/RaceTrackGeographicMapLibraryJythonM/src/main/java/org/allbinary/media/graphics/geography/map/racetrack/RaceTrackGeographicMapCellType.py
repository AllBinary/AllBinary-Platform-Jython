# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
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
# package org.allbinary.media.graphics.geography.map.racetrack

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


@java_inherited_overloads
class RaceTrackGeographicMapCellType(GeographicMapCellType):
    def _java_defaults(self):
        vars(self).setdefault("name", None)
        vars(self).setdefault("travelCost", 0)

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
        if "travelCost" not in vars(self): self.travelCost = 0
    

    @java_hints(name="str", type_="int", travelCost="int", reset="int")
    def __init__(self, name, type_, travelCost, reset):
        RaceTrackGeographicMapCellType._java_defaults(self)
        super(RaceTrackGeographicMapCellType, self).__init__(type_, reset)
        RaceTrackGeographicMapCellType._init_fields(self)
        self.name = name
        self.travelCost = travelCost
    

    def getTravelCost(self):
        return self.travelCost
# from org.allbinary.string.CommonStrings import CommonStrings


