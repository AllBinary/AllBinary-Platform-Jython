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
    def isSameCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        if fromColumn == goColumn and fromRow == goRow:
            return True
        else:
            return False
    

    def createAllBinaryTiledLayerArray(self, geographicMapInterfaceArray):
        from ab.org.allbinary.layer.Layer import Layer
        tiledLayerArray = [None] * (len(geographicMapInterfaceArray))
        return self.getAllBinaryTiledLayerArray(geographicMapInterfaceArray, tiledLayerArray, 0)
    

    def getAllBinaryTiledLayerArray(self, geographicMapInterfaceArray, tiledLayerArray, startIndex):
        from ab.org.allbinary.layer.Layer import Layer
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        count = 0
        index = size + startIndex
        while True:
            index = index - 1
            if not (index >= startIndex): break
            geographicMapInterface = geographicMapInterfaceArray[index]
            count = count + 1
            tiledLayerArray[(count - 1)] = geographicMapInterface.getAllBinaryTiledLayer()
        return tiledLayerArray
    

    def move(self, geographicMapInterfaceArray, dx, dy):
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            geographicMapInterface = geographicMapInterfaceArray[index]
            geographicMapInterface.getAllBinaryTiledLayer().moveDXY(dx, dy)
    

    def setPosition(self, geographicMapInterfaceArray, x, y):
        geographicMapInterface = None
        size = len(geographicMapInterfaceArray)
        index = size
        while True:
            index = index - 1
            if not (index >= 0): break
            geographicMapInterface = geographicMapInterfaceArray[index]
            geographicMapInterface.getAllBinaryTiledLayer().setPosition(x, y, geographicMapInterface.getAllBinaryTiledLayer().getZP())
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


def _BasicGeographicMapUtil_instance():
    return BasicGeographicMapUtil()

lazy_static(BasicGeographicMapUtil, "instance", _BasicGeographicMapUtil_instance)

