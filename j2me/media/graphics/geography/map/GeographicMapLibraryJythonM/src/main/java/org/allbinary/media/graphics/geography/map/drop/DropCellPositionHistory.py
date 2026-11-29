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
# package org.allbinary.media.graphics.geography.map.drop

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class DropCellPositionHistory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        from ab.org.allbinary.graphics.CellPositionFactory import CellPositionFactory
        self.cellPositionFactory = CellPositionFactory.getInstance()
        self.positionList = BasicArrayListD()
        self.layerList = BasicArrayListD()

    def __init__(self):
        DropCellPositionHistory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DropCellPositionHistory.SINGLETON
    

    def add(self, cellPosition, layerInterface):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        self.positionList.add(cellPosition)
        self.layerList.add(layerInterface)
    

    def addAll(self, list_, layerInterface):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        for index in range(list_.size() - 1, 0 - 1, -1):
            self.add(list_.get(index), layerInterface)
    

    def remove(self, cellPosition):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        index = self.positionList.indexOf(cellPosition)
        if index >= 0:
            self.positionList.removeAt(index)
            self.layerList.removeAt(index)
    

    def removeAll(self, layerInterface):
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        index = 0
        while index != -1:
            index = self.layerList.indexOf(layerInterface)
            if index >= 0:
                self.positionList.removeAt(index)
                self.layerList.removeAt(index)
    

    def clear(self):
        self.positionList.clear()
        self.layerList.clear()
    

    def isCellPositionWithDrop(self, cellPosition):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        return self.positionList.contains(cellPosition)
    

    def anyCellPositionWithDrop(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        for index in range(list_.size() - 1, 0 - 1, -1):
            if self.isCellPositionWithDrop(list_.get(index)):
                return True
        return False
    

    def getCellPositionWithDrop(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        cellPosition = None
        for index in range(list_.size() - 1, 0 - 1, -1):
            cellPosition = list_.get(index)
            if self.isCellPositionWithDrop(cellPosition):
                return cellPosition
        return self.cellPositionFactory.NONE
    

    def getLayerInterface(self, cellPosition):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        index = self.positionList.indexOf(cellPosition)
        if index >= 0:
            return self.layerList.get(index)
        else:
            return AllBinaryLayer.NULL_ALLBINARY_LAYER
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.graphics.CellPosition import CellPosition
# from org.allbinary.graphics.CellPositionFactory import CellPositionFactory
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer


def _DropCellPositionHistory_SINGLETON():
    return DropCellPositionHistory()

lazy_static(DropCellPositionHistory, "SINGLETON", _DropCellPositionHistory_SINGLETON)

