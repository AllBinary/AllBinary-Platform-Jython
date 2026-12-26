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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CellPositionsUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        self.reusableSingleThreadedSurroundingList = BasicArrayListS(8)
        self.surroundArray = [[-1, -1], [0, -1], [1, -1], [-1, 1], [0, 1], [1, 1], [1, 0], [-1, 0]]

    def __init__(self):
        CellPositionsUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return CellPositionsUtil.instance
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", topRightGeographicMapCellPosition="GeographicMapCellPosition", columns="int", rows="int", reusableList="BasicArrayList")
    def getAll(self, geographicMapInterface, topRightGeographicMapCellPosition, columns, rows, reusableList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        reusableList.clear()
        geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        lastColumn = topRightGeographicMapCellPosition.getColumn() + columns
        lastRow = topRightGeographicMapCellPosition.getRow() + rows
        if (columns > 1 and lastColumn > geographicMapInterface.getAllBinaryTiledLayer().getColumns()) or (rows > 1 and lastRow > geographicMapInterface.getAllBinaryTiledLayer().getRows()):
            return reusableList
        for rowIndex in range(0, rows):
            for columnIndex in range(0, columns):
                geographicMapCellPosition = geographicMapCellPositionFactory.getAt(topRightGeographicMapCellPosition.getColumn() + columnIndex, topRightGeographicMapCellPosition.getRow() + rowIndex)
                reusableList.add(geographicMapCellPosition)
        return reusableList
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", occupyList="BasicArrayList", reusableList="BasicArrayList")
    def getAllSurrounding(self, geographicMapInterface, occupyList, reusableList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        reusableList.clear()
        for index in range((_jw if [_jw for _jw in (occupyList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            layerGeographicMapCellPosition = occupyList.get(index)
            surroundingGeographicMapCellPositionList = self.getAllSurroundingAt(geographicMapInterface, layerGeographicMapCellPosition, self.reusableSingleThreadedSurroundingList)
            for index2 in range((_jw if [_jw for _jw in (surroundingGeographicMapCellPositionList.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                geographicMapCellPosition = surroundingGeographicMapCellPositionList.get(index2)
                if not (reusableList.contains(geographicMapCellPosition)) and not (occupyList.contains(geographicMapCellPosition)):
                    reusableList.add(geographicMapCellPosition)
        return reusableList
    

    # throws Exception
    @java_hints(geographicMapInterface="BasicGeographicMap", layerGeographicMapCellPosition="GeographicMapCellPosition", reusableSurroundingList="BasicArrayList")
    def getAllSurroundingAt(self, geographicMapInterface, layerGeographicMapCellPosition, reusableSurroundingList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        reusableSurroundingList.clear()
        geographicMapCellPositionFactory = geographicMapInterface.getGeographicMapCellPositionFactory()
        tiledLayer = geographicMapInterface.getAllBinaryTiledLayer()
        row = 0
        column = 0
        for index in range(0, 8):
            column = layerGeographicMapCellPosition.getColumn() + self.surroundArray[index][0]
            row = layerGeographicMapCellPosition.getRow() + self.surroundArray[index][1]
            if tiledLayer.isOnTileLayer(column, row):
                geographicMapCellPosition = geographicMapCellPositionFactory.getAt(column, row)
                reusableSurroundingList.add(geographicMapCellPosition)
        return reusableSurroundingList
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.util.BasicArrayListS import BasicArrayListS


def _CellPositionsUtil_instance():
    return CellPositionsUtil()

lazy_static(CellPositionsUtil, "instance", _CellPositionsUtil_instance)

