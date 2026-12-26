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


class SimpleGeographicMap(object):

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()
        if "id" not in vars(self): self.id = None
        if "name" not in vars(self): self.name = None
        if "cellTypeIdToGeographicMapCellType" not in vars(self): self.cellTypeIdToGeographicMapCellType = None
        if "tiledLayer" not in vars(self): self.tiledLayer = None
        self.foregroundBasicColor = BasicColorFactory.getInstance().NULL_COLOR
        self.backgroundBasicColor = BasicColorFactory.getInstance().NULL_COLOR
        self.geographicMapCellTypeFactory = GeographicMapCellTypeFactory.getInstance()
    

    @java_hints(id="int", name="str", cellTypeIdToGeographicMapCellType="list[int]", tiledLayer="AllBinaryTiledLayer", foregroundBasicColor="BasicColor", backgroundBasicColor="BasicColor")
    def __init__(self, id, name, cellTypeIdToGeographicMapCellType, tiledLayer, foregroundBasicColor, backgroundBasicColor):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        SimpleGeographicMap._init_fields(self)
        self.id = id
        self.name = name
        self.cellTypeIdToGeographicMapCellType = cellTypeIdToGeographicMapCellType
        self.tiledLayer = tiledLayer
        self.setBackgroundBasicColor(backgroundBasicColor)
        self.setForegroundBasicColor(foregroundBasicColor)
    

    def getId(self):
        return self.id
    

    def getName(self):
        return self.name
    

    def reset(self):
        pass
    

    def getAllBinaryTiledLayer(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        return self.tiledLayer
    

    # throws Exception
    @java_hints(cellPosition="GeographicMapCellPosition")
    def getCellTypeAt(self, cellPosition):
        i_column = cellPosition.getColumn()
        i_row = cellPosition.getRow()
        cellTypeId = self.tiledLayer.getCell(i_column, i_row)
        if cellTypeId < 0:
            cellTypeId = self.tiledLayer.getAnimatedTile(cellTypeId)
        return self.geographicMapCellTypeFactory.get(self.cellTypeIdToGeographicMapCellType[cellTypeId])
    

    @java_hints(cellTypeId="int")
    def getCellTypeFromMapCellTypeInt(self, cellTypeId):
        return self.cellTypeIdToGeographicMapCellType[cellTypeId]
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.foregroundBasicColor
    

    @java_hints(foregroundBasicColor="BasicColor")
    def setForegroundBasicColor(self, foregroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.foregroundBasicColor = foregroundBasicColor
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.backgroundBasicColor
    

    @java_hints(backgroundBasicColor="BasicColor")
    def setBackgroundBasicColor(self, backgroundBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.backgroundBasicColor = backgroundBasicColor
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.media.graphics.geography.map.GeographicMapCellTypeFactory import GeographicMapCellTypeFactory


