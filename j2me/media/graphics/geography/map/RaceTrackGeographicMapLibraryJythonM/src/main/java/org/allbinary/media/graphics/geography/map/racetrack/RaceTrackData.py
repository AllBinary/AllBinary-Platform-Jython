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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class RaceTrackData(object):

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.logic.NullUtil import NullUtil
        self.tileSetImage = NullImage.NULL_IMAGE
        self.miniTileSetImage = NullImage.NULL_IMAGE
        self.cellWidth = 0
        self.cellHeight = 0
        self.miniCellWidth = 0
        self.miniCellHeight = 0
        self.mapArray = NullUtil.getInstance().NULL_INT_ARRAY_ARRAY
        self.cellTypeIdToGeographicMapCellTypeArray = NullUtil.getInstance().NULL_INT_ARRAY
        self.NO_OVER_PASSES_ARRAY = [None] * (0)
        self.overPassGeographicMapCellPositionArray = self.NO_OVER_PASSES_ARRAY
        if "id" not in vars(self): self.id = None
    

    @java_hints(id="int", cellWidth="int", cellHeight="int", miniCellWidth="int", miniCellHeight="int", cellTypeIdToGeographicMapCellTypeArray="list[int]", mapArray="list[list[int]]")
    def __init__(self, id, cellWidth, cellHeight, miniCellWidth, miniCellHeight, cellTypeIdToGeographicMapCellTypeArray, mapArray):
        RaceTrackData._init_fields(self)
        self.id = id
        self.cellWidth = cellWidth
        self.cellHeight = cellHeight
        self.miniCellWidth = miniCellWidth
        self.miniCellHeight = miniCellHeight
        self.mapArray = mapArray
        self.cellTypeIdToGeographicMapCellTypeArray = cellTypeIdToGeographicMapCellTypeArray
    

    @java_hints(mapArray="list[list[int]]")
    def setMapArray(self, mapArray):
        self.mapArray = mapArray
    

    def getMapArray(self):
        return self.mapArray
    

    @java_hints(cellTypeIdToGeographicMapCellTypeArray="list[int]")
    def setCellTypeIdToGeographicMapCellTypeArray(self, cellTypeIdToGeographicMapCellTypeArray):
        self.cellTypeIdToGeographicMapCellTypeArray = cellTypeIdToGeographicMapCellTypeArray
    

    def getCellTypeIdToGeographicMapCellTypeArray(self):
        return self.cellTypeIdToGeographicMapCellTypeArray
    

    @java_hints(cellWidth="int")
    def setCellWidth(self, cellWidth):
        self.cellWidth = cellWidth
    

    def getCellWidth(self):
        return self.cellWidth
    

    @java_hints(cellHeight="int")
    def setCellHeight(self, cellHeight):
        self.cellHeight = cellHeight
    

    def getCellHeight(self):
        return self.cellHeight
    

    def getOverPassGeographicMapCellPositionArray(self):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        return self.overPassGeographicMapCellPositionArray
    

    @java_hints(overPassGeographicMapCellPositionArray="list[CellPosition]")
    def setOverPassGeographicMapCellPositionArray(self, overPassGeographicMapCellPositionArray):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        self.overPassGeographicMapCellPositionArray = overPassGeographicMapCellPositionArray
    

    def getTileSetImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.tileSetImage
    

    @java_hints(tileSetImage="Image")
    def setTileSetImage(self, tileSetImage):
        from ab.javax.microedition.lcdui.Image import Image
        self.tileSetImage = tileSetImage
    

    def getMiniTileSetImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.miniTileSetImage
    

    @java_hints(miniTileSetImage="Image")
    def setMiniTileSetImage(self, miniTileSetImage):
        from ab.javax.microedition.lcdui.Image import Image
        self.miniTileSetImage = miniTileSetImage
    

    def getMiniCellWidth(self):
        return self.miniCellWidth
    

    @java_hints(miniCellWidth="int")
    def setMiniCellWidth(self, miniCellWidth):
        self.miniCellWidth = miniCellWidth
    

    def getMiniCellHeight(self):
        return self.miniCellHeight
    

    @java_hints(miniCellHeight="int")
    def setMiniCellHeight(self, miniCellHeight):
        self.miniCellHeight = miniCellHeight
    

    @java_hints(id="int")
    def setId(self, id):
        self.id = id
    

    def getId(self):
        return self.id
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.logic.NullUtil import NullUtil


