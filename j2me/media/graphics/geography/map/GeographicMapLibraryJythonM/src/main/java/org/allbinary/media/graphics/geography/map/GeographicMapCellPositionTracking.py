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
# package org.allbinary.media.graphics.geography.map

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class GeographicMapCellPositionTracking(object):

    def _init_fields(self):
        self.currentGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.previousGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.newGeographicMapCellPosition = SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        self.currentCellType = GeographicMapCellType.NULL_GEOGRAPHIC_MAP_CELL_TYPE
    

    def __init__(self):
        GeographicMapCellPositionTracking._init_fields(self)
    

    # throws Exception
    @java_hints(geographicMap="BasicGeographicMap")
    def getCurrentOverCellType(self, geographicMap):
        geographicMapCellPosition = self.currentGeographicMapCellPosition
        if geographicMapCellPosition is not self.previousGeographicMapCellPosition:
            self.currentCellType = geographicMap.getCellTypeAt(geographicMapCellPosition)
        return self.currentCellType
    

    # throws Exception
    @java_hints(gameCanvasInterface="AllBinaryGameCanvasInterface", layer="AllBinaryLayer")
    def updateStart(self, gameCanvasInterface, layer):
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.game.displayable.canvas.AllBinaryGameCanvasInterface import AllBinaryGameCanvasInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        if gameCanvasInterface is not SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION:
            geographicMapCompositeInterface = gameCanvasInterface.getLayerManager()
            geographicMapInterface = geographicMapCompositeInterface.getGeographicMapInterface()[0]
            self.newGeographicMapCellPosition = geographicMapInterface.getCellPositionAtXY(layer.getXP() + layer.getHalfWidth(), layer.getYP() + layer.getHalfHeight())
            if self.newGeographicMapCellPosition is not self.currentGeographicMapCellPosition:
                self.currentGeographicMapCellPosition = self.newGeographicMapCellPosition
                return True
        return False
    

    def updateEnd(self):
        if self.currentGeographicMapCellPosition is not self.previousGeographicMapCellPosition:
            self.previousGeographicMapCellPosition = self.currentGeographicMapCellPosition
            return True
        return False
    

    def getPreviousGeographicMapCellPosition(self):
        return self.previousGeographicMapCellPosition
    

    def getCurrentGeographicMapCellPosition(self):
        return self.currentGeographicMapCellPosition
# from org.allbinary.game.displayable.canvas.AllBinaryGameCanvasInterface import AllBinaryGameCanvasInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellType import GeographicMapCellType


