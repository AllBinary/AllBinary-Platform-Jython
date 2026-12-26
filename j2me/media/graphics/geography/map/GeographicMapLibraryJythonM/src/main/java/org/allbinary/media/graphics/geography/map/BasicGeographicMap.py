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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMap import SimpleGeographicMap
from ab.org.allbinary.media.graphics.geography.map.GeographicMapInterface import GeographicMapInterface


@java_inherited_overloads
class BasicGeographicMap(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(SimpleGeographicMap, GeographicMapInterface))
    NULL_BASIC_GEOGRAPHIC_MAP_ARRAY = [None] * (0)
    def _java_defaults(self):
        vars(self).setdefault("mathUtil", None)
        vars(self).setdefault("geographicMapCellPositionFactory", None)
        vars(self).setdefault("geographicMapCellPositionFactoryInterface", None)
        vars(self).setdefault("geographicMapCellTypeFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.math.MathUtil import MathUtil
        self.mathUtil = MathUtil.getInstance()
        if "geographicMapCellPositionFactory" not in vars(self): self.geographicMapCellPositionFactory = None
        if "geographicMapCellPositionFactoryInterface" not in vars(self): self.geographicMapCellPositionFactoryInterface = None
        if "geographicMapCellTypeFactory" not in vars(self): self.geographicMapCellTypeFactory = None
    

    @java_hints(id="int", name="str", cellTypeIdToGeographicMapCellType="list[int]", tiledLayer="AllBinaryTiledLayer", foregroundBasicColor="BasicColor", backgroundBasicColor="BasicColor", geographicMapCellPositionFactoryInterface="GeographicMapCellPositionFactoryInterface", geographicMapCellPositionBaseFactory="GeographicMapCellPositionBaseFactory", geographicMapCellTypeFactory="GeographicMapCellTypeFactory")
    def __init__(self, id, name, cellTypeIdToGeographicMapCellType, tiledLayer, foregroundBasicColor, backgroundBasicColor, geographicMapCellPositionFactoryInterface, geographicMapCellPositionBaseFactory, geographicMapCellTypeFactory):
        BasicGeographicMap._java_defaults(self)
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(BasicGeographicMap, self).__init__(id, name, cellTypeIdToGeographicMapCellType, tiledLayer, foregroundBasicColor, backgroundBasicColor)
        BasicGeographicMap._init_fields(self)
        self.geographicMapCellPositionFactoryInterface = geographicMapCellPositionFactoryInterface
        self.geographicMapCellPositionFactory = geographicMapCellPositionBaseFactory.getInstance(self)
        self.geographicMapCellTypeFactory = geographicMapCellTypeFactory
    

    # throws Exception
    @java_hints(direction="int", oldGeographicMapCellPosition="GeographicMapCellPosition")
    def getCellPosition(self, direction, oldGeographicMapCellPosition):
        switch_value = direction
        if switch_value in (0,):
                return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn() - 1, oldGeographicMapCellPosition.getRow())
        elif switch_value in (1,):
                return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn() + 1, oldGeographicMapCellPosition.getRow())
        elif switch_value in (2,):
                return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() - 1)
        elif switch_value in (3,):
                return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() + 1)
        else:
                raise Exception("Only Four Directions")
    

    # throws Exception
    @java_hints(direction="int", oldGeographicMapCellPosition="GeographicMapCellPosition")
    def getCellPositionNoThrow(self, direction, oldGeographicMapCellPosition):
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        switch_value = direction
        if switch_value in (0,):
                if oldGeographicMapCellPosition.getColumn() - 1 >= 0:
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn() - 1, oldGeographicMapCellPosition.getRow())
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getColumn() + 1 < self.getAllBinaryTiledLayer().getColumns():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn() + 1, oldGeographicMapCellPosition.getRow())
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getRow() - 1 >= 0:
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() - 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getRow() + 1 < self.getAllBinaryTiledLayer().getRows():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() + 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        elif switch_value in (1,):
                if oldGeographicMapCellPosition.getColumn() + 1 < self.getAllBinaryTiledLayer().getColumns():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn() + 1, oldGeographicMapCellPosition.getRow())
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getRow() - 1 >= 0:
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() - 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getRow() + 1 < self.getAllBinaryTiledLayer().getRows():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() + 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        elif switch_value in (2,):
                if oldGeographicMapCellPosition.getRow() - 1 >= 0:
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() - 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                if oldGeographicMapCellPosition.getRow() + 1 < self.getAllBinaryTiledLayer().getRows():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() + 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        elif switch_value in (3,):
                if oldGeographicMapCellPosition.getRow() + 1 < self.getAllBinaryTiledLayer().getRows():
                    return self.geographicMapCellPositionFactory.getAt(oldGeographicMapCellPosition.getColumn(), oldGeographicMapCellPosition.getRow() + 1)
                else:
                    return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        else:
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(oldGeographicMapCellPosition="GeographicMapCellPosition", newGeographicMapCellPosition="GeographicMapCellPosition")
    def isOfFourDirections(self, oldGeographicMapCellPosition, newGeographicMapCellPosition):
        for index in range(0, 4):
            if newGeographicMapCellPosition is self.getCellPositionNoThrow(index, oldGeographicMapCellPosition):
                return True
        return False
    

    # throws Exception
    @java_hints(x="int", y="int")
    def getCellPositionAtXY(self, x, y):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        allBinaryTiledLayer = self.getAllBinaryTiledLayer()
        i_column = self.mathUtil.abs(java_divide(x, allBinaryTiledLayer.getCellHeight()))
        i_row = self.mathUtil.abs(java_divide(y, allBinaryTiledLayer.getCellWidth()))
        return self.geographicMapCellPositionFactory.getAt(i_column, i_row)
    

    @java_hints(x="int", y="int")
    def getCellPositionAtXYNoThrow(self, x, y):
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.media.graphics.geography.map.SimpleGeographicMapCellPositionFactory import SimpleGeographicMapCellPositionFactory
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        allBinaryTiledLayer = self.getAllBinaryTiledLayer()
        i_column = self.mathUtil.abs(java_divide(x, allBinaryTiledLayer.getCellHeight()))
        i_row = self.mathUtil.abs(java_divide(y, allBinaryTiledLayer.getCellWidth()))
        if allBinaryTiledLayer.getColumns() > i_column and allBinaryTiledLayer.getRows() > i_row:
            try:
                return self.geographicMapCellPositionFactory.getAt(i_column, i_row)
            except Exception as e:
                return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
        else:
            return SimpleGeographicMapCellPositionFactory.NULL_GEOGRAPHIC_MAP_CELL_POSITION
    

    # throws Exception
    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def isOnMap(self, geographicMapCellPosition):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        allBinaryTiledLayer = self.getAllBinaryTiledLayer()
        i_column = geographicMapCellPosition.getColumn()
        i_row = geographicMapCellPosition.getRow()
        if allBinaryTiledLayer.getColumns() > i_column and allBinaryTiledLayer.getRows() > i_row:
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(x="int", y="int", x2="int", y2="int", geographicMapCellPositionList="BasicArrayList")
    def getCellPositionAtNoThrow(self, x, y, x2, y2, geographicMapCellPositionList):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        geographicMapCellPositionList.clear()
        allBinaryTiledLayer = self.getAllBinaryTiledLayer()
        i_columnMin = self.mathUtil.abs(java_divide(x, allBinaryTiledLayer.getCellHeight()))
        i_rowMin = self.mathUtil.abs(java_divide(y, allBinaryTiledLayer.getCellWidth()))
        i_columnMax = self.mathUtil.abs(java_divide(x2, allBinaryTiledLayer.getCellHeight())) + 1
        i_rowMax = self.mathUtil.abs(java_divide(y2, allBinaryTiledLayer.getCellWidth())) + 1
        for columnIndex in range(i_columnMin, i_columnMax):
            for rowIndex in range(i_rowMin, i_rowMax):
                if allBinaryTiledLayer.getColumns() > columnIndex and allBinaryTiledLayer.getRows() > rowIndex:
                    geographicMapCellPositionList.add(self.geographicMapCellPositionFactory.getAt(columnIndex, rowIndex))
        return geographicMapCellPositionList
    

    # throws Exception
    @java_hints(layer="Layer", currentCellPositionArray="list[list[GeographicMapCellPosition]]", cellPositionArray="list[list[GeographicMapCellPosition]]")
    def getCellPositionsAt(self, layer, currentCellPositionArray, cellPositionArray):
        from ab.org.allbinary.layer.Layer import Layer
        hasChanged = False
        size = len(cellPositionArray)
        size2 = len(cellPositionArray[0])
        xPortion = java_divide(layer.getXP(), ((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        yPortion = java_divide(layer.getYP(), ((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
        for index in range(0, size):
            for index2 in range(0, size2):
                x = (_jw if [_jw for _jw in (xPortion * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                y = (_jw if [_jw for _jw in (yPortion * index,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                cellPositionArray[index].__setitem__(index2, self.getCellPositionAtXY(x, y))
                if currentCellPositionArray[index][index2] is not cellPositionArray[index][index2]:
                    hasChanged = True
        return hasChanged
    

    # throws Exception
    @java_hints(x="int", y="int")
    def getCellTypeAtXY(self, x, y):
        cellPosition = self.getCellPositionAtXY(x, y)
        return self.getCellTypeAt(cellPosition)
    

    def getGeographicMapCellPositionFactory(self):
        return self.geographicMapCellPositionFactory
    

    def getGeographicMapCellPositionFactoryInterface(self):
        return self.geographicMapCellPositionFactoryInterface
    

    def getGeographicMapCellTypeFactory(self):
        return self.geographicMapCellTypeFactory
    

    def getId(self):
        return java_super_call(super(BasicGeographicMap, self), "getId")
    

    def getName(self):
        return java_super_call(super(BasicGeographicMap, self), "getName")
    

    def reset(self):
        java_super_call(super(BasicGeographicMap, self), "reset")
    

    def getAllBinaryTiledLayer(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        return java_super_call(super(BasicGeographicMap, self), "getAllBinaryTiledLayer")
    

    @java_hints(cellTypeId="int")
    def getCellTypeFromMapCellTypeInt(self, cellTypeId):
        return java_super_call(super(BasicGeographicMap, self), "getCellTypeFromMapCellTypeInt", cellTypeId)
    

    # throws Exception
    @java_hints(cellPosition="GeographicMapCellPosition")
    def getCellTypeAt(self, cellPosition):
        return java_super_call(super(BasicGeographicMap, self), "getCellTypeAt", cellPosition)
    

    def getForegroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(BasicGeographicMap, self), "getForegroundBasicColor")
    

    def getBackgroundBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return java_super_call(super(BasicGeographicMap, self), "getBackgroundBasicColor")
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.logic.math.MathUtil import MathUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList


