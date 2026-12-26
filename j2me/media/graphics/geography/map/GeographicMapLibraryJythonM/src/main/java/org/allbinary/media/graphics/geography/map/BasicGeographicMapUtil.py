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


class BasicGeographicMapUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()

    def __init__(self):
        BasicGeographicMapUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicGeographicMapUtil.instance
    

    # throws Exception
    @java_hints(direction="int", oldGeographicMapCellPosition="GeographicMapCellPosition")
    def getBorderingRow(self, direction, oldGeographicMapCellPosition):
        LOCATION_CHANGE = 1
        switch_value = direction
        if switch_value in (0,):
                return oldGeographicMapCellPosition.getRow()
        elif switch_value in (1,):
                return oldGeographicMapCellPosition.getRow()
        elif switch_value in (2,):
                return oldGeographicMapCellPosition.getRow() + LOCATION_CHANGE
        elif switch_value in (3,):
                return oldGeographicMapCellPosition.getRow() - LOCATION_CHANGE
        else:
                raise Exception("Only Four Directions")
    

    # throws Exception
    @java_hints(direction="int", oldGeographicMapCellPosition="GeographicMapCellPosition")
    def getBorderingColumn(self, direction, oldGeographicMapCellPosition):
        LOCATION_CHANGE = 1
        switch_value = direction
        if switch_value in (0,):
                return oldGeographicMapCellPosition.getColumn() - LOCATION_CHANGE
        elif switch_value in (1,):
                return oldGeographicMapCellPosition.getColumn() + LOCATION_CHANGE
        elif switch_value in (2,):
                return oldGeographicMapCellPosition.getColumn()
        elif switch_value in (3,):
                return oldGeographicMapCellPosition.getColumn()
        else:
                raise Exception("Only Four Directions")
    

    # throws Exception
    @java_hints(fromGeographicMapCellPosition="GeographicMapCellPosition", toGeographicMapCellPosition="GeographicMapCellPosition")
    def isSameCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        if fromColumn == goColumn and fromRow == goRow:
            return True
        else:
            return False
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]")
    def createAllBinaryTiledLayerArray(self, geographicMapInterfaceArray):
        from ab.org.allbinary.layer.Layer import Layer
        tiledLayerArray = [None] * (len(geographicMapInterfaceArray))
        return self.getAllBinaryTiledLayerArray(geographicMapInterfaceArray, tiledLayerArray, 0)
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", tiledLayerArray="list[Layer]", startIndex="int")
    def getAllBinaryTiledLayerArray(self, geographicMapInterfaceArray, tiledLayerArray, startIndex):
        from ab.org.allbinary.layer.Layer import Layer
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        count = 0
        index = (_jw if [_jw for _jw in (size + startIndex,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= startIndex:
            geographicMapInterface = geographicMapInterfaceArray[index]
            tiledLayerArray[([count for count in (count + 1,)][0] - 1 if count < 1073741823 else ([count for count in (count + 1,)][0] - 1 if count != 2147483647 else [count for count in (-2147483648,)][0] + 4294967295))] = geographicMapInterface.getAllBinaryTiledLayer()
        return tiledLayerArray
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", dx="int", dy="int")
    def move(self, geographicMapInterfaceArray, dx, dy):
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        index = size
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            geographicMapInterface = geographicMapInterfaceArray[index]
            geographicMapInterface.getAllBinaryTiledLayer().moveDXY(dx, dy)
    

    @java_hints(geographicMapInterfaceArray="list[BasicGeographicMap]", x="int", y="int")
    def setPosition(self, geographicMapInterfaceArray, x, y):
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        index = size
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            geographicMapInterface = geographicMapInterfaceArray[index]
            geographicMapInterface.getAllBinaryTiledLayer().setPosition(x, y, geographicMapInterface.getAllBinaryTiledLayer().getZP())
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _BasicGeographicMapUtil_instance():
    return BasicGeographicMapUtil()

lazy_static(BasicGeographicMapUtil, "instance", _BasicGeographicMapUtil_instance)

