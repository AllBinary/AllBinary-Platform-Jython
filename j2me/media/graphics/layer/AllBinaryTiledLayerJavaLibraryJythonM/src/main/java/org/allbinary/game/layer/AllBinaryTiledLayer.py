# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface
from ab.org.allbinary.layer.Layer import Layer
from ab.org.allbinary.layer.NamedInterface import NamedInterface


@java_inherited_overloads
class AllBinaryTiledLayer(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(Layer, NamedInterface, PaintableInterface))
    def _java_defaults(self):
        vars(self).setdefault("cellWidth", 0)
        vars(self).setdefault("cellHeight", 0)
        vars(self).setdefault("halfWidth", 0)
        vars(self).setdefault("halfHeight", 0)
        vars(self).setdefault("halfCellWidth", 0)
        vars(self).setdefault("halfCellHeight", 0)
        vars(self).setdefault("dataId", None)

    def _init_fields(self):
        if "cellWidth" not in vars(self): self.cellWidth = 0
        if "cellHeight" not in vars(self): self.cellHeight = 0
        if "halfWidth" not in vars(self): self.halfWidth = 0
        if "halfHeight" not in vars(self): self.halfHeight = 0
        if "halfCellWidth" not in vars(self): self.halfCellWidth = 0
        if "halfCellHeight" not in vars(self): self.halfCellHeight = 0
        if "dataId" not in vars(self): self.dataId = None
    

    @java_hints(dataId="int", width="int", height="int", cellWidth="int", cellHeight="int")
    def __init__(self, dataId, width, height, cellWidth, cellHeight):
        AllBinaryTiledLayer._java_defaults(self)
        super(AllBinaryTiledLayer, self).__init__(0, 0)
        AllBinaryTiledLayer._init_fields(self)
        self.dataId = dataId
        self.setLayerWidth(width)
        self.setLayerHeight(height)
        java_super_call(super(AllBinaryTiledLayer, self), "setPosition", 0, 0, 0)
        self.cellWidth = cellWidth
        self.cellHeight = cellHeight
        self.halfWidth = (self.getWidth() >> 1)
        self.halfHeight = (self.getHeight() >> 1)
        self.halfCellWidth = (int(cellWidth) >> (int(1) & 31))
        self.halfCellHeight = (int(cellHeight) >> (int(1) & 31))
    

    @java_hints(mapTwoDArray="list[list[int]]")
    def setCells(self, mapTwoDArray):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Start: r: ")
        stringBuffer.appendint(len(mapTwoDArray))
        stringBuffer.append(" c: ")
        stringBuffer.appendint(len(mapTwoDArray[0]))
        stringBuffer.append(" rows: ")
        stringBuffer.appendint(self.getRows())
        stringBuffer.append(" columns: ")
        stringBuffer.appendint(self.getColumns())
        self.logUtil.putF(unicode(stringBuffer), self, "setCells")
        rows = self.getRows()
        columns = self.getColumns()
        for col in range(0, columns):
            for row in range(0, rows):
                self.setCell(col, row, mapTwoDArray[row][col])
    

    @java_hints(mapTwoDArray="list[list[int]]", fromTileId="int", toTileId="int")
    def updateCells(self, mapTwoDArray, fromTileId, toTileId):
        rows = self.getRows()
        columns = self.getColumns()
        for col in range(0, columns):
            for row in range(0, rows):
                if fromTileId == mapTwoDArray[row][col]:
                    mapTwoDArray[row][col] = toTileId
                    self.setCell(col, row, mapTwoDArray[row][col])
    

    def getName(self):
        return __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getX2(self):
        return self.x + self.getWidth()
    

    def getY2(self):
        return self.y + self.getHeight()
    

    def getZ2(self):
        return int((self.z + self.getDepth()))
    

    def getCellWidth(self):
        return self.cellWidth
    

    def getCellHeight(self):
        return self.cellHeight
    

    @java_hints(col="int", row="int")
    def getCell(self, col, row):
        return -1
    

    def getColumns(self):
        return -1
    

    def getRows(self):
        return -1
    

    @java_hints(col="int", row="int", tileIndex="int")
    def setCell(self, col, row, tileIndex):
        pass
    

    def getHalfWidth(self):
        return self.halfWidth
    

    def getHalfHeight(self):
        return self.halfHeight
    

    def getDataId(self):
        return self.dataId
    

    def getHalfCellWidth(self):
        return self.halfCellWidth
    

    def getHalfCellHeight(self):
        return self.halfCellHeight
    

    @java_hints(column="int", row="int")
    def isOnTileLayer(self, column, row):
        if self.getColumns() > column and self.getRows() > row and row >= 0 and column >= 0:
            return True
        else:
            return False
    

    @java_hints(animationTileIndex="int")
    def getAnimatedTile(self, animationTileIndex):
        return animationTileIndex
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


