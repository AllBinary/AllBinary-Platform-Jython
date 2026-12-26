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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory


@java_inherited_overloads
class RaceTrackGeographicMapCellTypeFactory(GeographicMapCellTypeFactory):
    instanceC = None
    def _java_defaults(self):
        vars(self).setdefault("EMPTY_CELL_TYPE", None)
        vars(self).setdefault("EASY_CELL_TYPE", None)
        vars(self).setdefault("BOTTOM_LEFT_TURN_ROAD_CELL_TYPE", None)
        vars(self).setdefault("BOTTOM_RIGHT_TURN_ROAD_CELL_TYPE", None)
        vars(self).setdefault("TOP_LEFT_TURN_ROAD_CELL_TYPE", None)
        vars(self).setdefault("TOP_RIGHT_TURN_ROAD_CELL_TYPE", None)
        vars(self).setdefault("HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE", None)
        vars(self).setdefault("VERTICAL_STRAIGHT_ROAD_CELL_TYPE", None)
        vars(self).setdefault("START_LINE_ROAD_CELL_TYPE", None)
        vars(self).setdefault("DEFAULT_FINISH_LINE_ROAD_CELL_TYPE", None)
        vars(self).setdefault("FINISH_LINE_ROAD_CELL_TYPE", None)

    def _init_fields(self):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        self.EMPTY_CELL_TYPE = GeographicMapCellType(0, -1)
        self.EASY_CELL_TYPE = self.EMPTY_CELL_TYPE
        if "BOTTOM_LEFT_TURN_ROAD_CELL_TYPE" not in vars(self): self.BOTTOM_LEFT_TURN_ROAD_CELL_TYPE = None
        if "BOTTOM_RIGHT_TURN_ROAD_CELL_TYPE" not in vars(self): self.BOTTOM_RIGHT_TURN_ROAD_CELL_TYPE = None
        if "TOP_LEFT_TURN_ROAD_CELL_TYPE" not in vars(self): self.TOP_LEFT_TURN_ROAD_CELL_TYPE = None
        if "TOP_RIGHT_TURN_ROAD_CELL_TYPE" not in vars(self): self.TOP_RIGHT_TURN_ROAD_CELL_TYPE = None
        if "HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE" not in vars(self): self.HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE = None
        if "VERTICAL_STRAIGHT_ROAD_CELL_TYPE" not in vars(self): self.VERTICAL_STRAIGHT_ROAD_CELL_TYPE = None
        if "START_LINE_ROAD_CELL_TYPE" not in vars(self): self.START_LINE_ROAD_CELL_TYPE = None
        if "DEFAULT_FINISH_LINE_ROAD_CELL_TYPE" not in vars(self): self.DEFAULT_FINISH_LINE_ROAD_CELL_TYPE = None
        self.FINISH_LINE_ROAD_CELL_TYPE = GeographicMapCellType.NULL_GEOGRAPHIC_MAP_CELL_TYPE
    

    @staticmethod
    def getInstance():
        return RaceTrackGeographicMapCellTypeFactory.instanceC
    

    def __init__(self):
        RaceTrackGeographicMapCellTypeFactory._java_defaults(self)
        from ab.org.allbinary.media.graphics.geography.map.racetrack.RaceTrackGeographicMapCellTypes import RaceTrackGeographicMapCellTypes
        super(RaceTrackGeographicMapCellTypeFactory, self).__init__()
        RaceTrackGeographicMapCellTypeFactory._init_fields(self)
        raceTrackGeographicMapCellTypes = RaceTrackGeographicMapCellTypes.getInstance()
        self.BOTTOM_LEFT_TURN_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.BOTTOM_LEFT_TURN_ROAD_CELL_TYPE
        self.BOTTOM_RIGHT_TURN_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.BOTTOM_RIGHT_TURN_ROAD_CELL_TYPE
        self.TOP_LEFT_TURN_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.TOP_LEFT_TURN_ROAD_CELL_TYPE
        self.TOP_RIGHT_TURN_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.TOP_RIGHT_TURN_ROAD_CELL_TYPE
        self.HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.HORIZONTAL_STRAIGHT_ROAD_CELL_TYPE
        self.VERTICAL_STRAIGHT_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.VERTICAL_STRAIGHT_ROAD_CELL_TYPE
        self.START_LINE_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.START_LINE_ROAD_CELL_TYPE
        self.DEFAULT_FINISH_LINE_ROAD_CELL_TYPE = raceTrackGeographicMapCellTypes.DEFAULT_FINISH_LINE_ROAD_CELL_TYPE
    

    def getStartType(self):
        return self.START_LINE_ROAD_CELL_TYPE.getType()
    

    def getEndType(self):
        return self.FINISH_LINE_ROAD_CELL_TYPE.getType()
    

    def getEmptyType(self):
        return self.EMPTY_CELL_TYPE.getType()
    

    @java_hints(cellType="GeographicMapCellType")
    def isPath(self, cellType):
        from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType
        if cellType is not self.EMPTY_CELL_TYPE and cellType is not self.EASY_CELL_TYPE:
            return True
        return False
# from org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


def _RaceTrackGeographicMapCellTypeFactory_instanceC():
    return RaceTrackGeographicMapCellTypeFactory()

lazy_static(RaceTrackGeographicMapCellTypeFactory, "instanceC", _RaceTrackGeographicMapCellTypeFactory_instanceC)

