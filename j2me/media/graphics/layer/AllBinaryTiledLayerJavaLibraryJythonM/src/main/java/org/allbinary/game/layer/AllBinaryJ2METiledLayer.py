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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer


@java_inherited_overloads
class AllBinaryJ2METiledLayer(AllBinaryTiledLayer):
    def _java_defaults(self):
        vars(self).setdefault("tiledLayerP", None)
        vars(self).setdefault("debugColor", 0)
        vars(self).setdefault("font2", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Font import Font
        if "tiledLayerP" not in vars(self): self.tiledLayerP = None
        if "debugColor" not in vars(self): self.debugColor = 0
        self.font2 = Font.getFont(Font.FACE_SYSTEM, Font.STYLE_PLAIN, 4)
    

    def __init__(self, dataId, tiledLayer, mapTwoDArray, debugColor):
        AllBinaryJ2METiledLayer._java_defaults(self)
        from ab.javax.microedition.lcdui.game.TiledLayer import TiledLayer
        super(AllBinaryJ2METiledLayer, self).__init__(dataId, tiledLayer.getWidth(), tiledLayer.getHeight(), tiledLayer.getCellWidth(), tiledLayer.getCellHeight())
        AllBinaryJ2METiledLayer._init_fields(self)
        self.tiledLayerP = tiledLayer
        self.debugColor = debugColor
        self.setCells(mapTwoDArray)
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.tiledLayerP.paint(graphics)
    

    def paintDebug(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        font = graphics.getFont()
        graphics.setFont(self.font2)
        graphics.setColor(self.debugColor)
        x = self.tiledLayerP.getX()
        y = self.tiledLayerP.getY()
        firstColumn = 0
        firstRow = 0
        totalColumns = self.tiledLayerP.getColumns()
        totalRows = self.tiledLayerP.getRows()
        x0 = x
        tile = 0
        tileHeight = self.tiledLayerP.getCellHeight()
        tileWidth = self.tiledLayerP.getCellWidth()
        commonSeps = CommonSeps.getInstance()
        stringMaker = StringMaker()
        rowIndex = firstRow
        while rowIndex < totalRows:
            # continue skips the update below
            x = x0
            columnIndex = firstColumn
            while columnIndex < totalColumns:
                # continue skips the update below
                tile = self.tiledLayerP.getCell(columnIndex, rowIndex)
                if tile < 0:
                    tile = self.tiledLayerP.getAnimatedTile(tile)
                if tile == 0:
                    continue
                tile -= 1
                stringMaker.delete(0, stringMaker.length())
                graphics.drawString(unicode(stringMaker.appendint(columnIndex).append(commonSeps.COMMA).appendint(rowIndex).append(commonSeps.COLON).appendint(tile)), x + 5, y + 10, 0)
                columnIndex += 1
                x += tileWidth
            rowIndex += 1
            y += tileHeight
        graphics.setFont(font)
    

    def moveDXY(self, dx, dy):
        self.tiledLayerP.move(dx, dy)
        java_super_call(super(AllBinaryJ2METiledLayer, self), "moveDXY", -dx, -dy)
    

    def setPosition(self, x, y, z):
        self.tiledLayerP.setPosition(x, y)
        java_super_call(super(AllBinaryJ2METiledLayer, self), "setPosition", -x, -y, z)
    

    def getTiledLayer(self):
        from ab.javax.microedition.lcdui.game.TiledLayer import TiledLayer
        return self.tiledLayerP
    

    def getCellWidth(self):
        return self.tiledLayerP.getCellWidth()
    

    def getCellHeight(self):
        return self.tiledLayerP.getCellHeight()
    

    def getCell(self, col, row):
        return self.tiledLayerP.getCell(col, row)
    

    def getColumns(self):
        return self.tiledLayerP.getColumns()
    

    def getRows(self):
        return self.tiledLayerP.getRows()
    

    def setCell(self, col, row, index):
        self.tiledLayerP.setCell(col, row, index)
    

    def getAnimatedTile(self, animationTileIndex):
        return self.tiledLayerP.getAnimatedTile(animationTileIndex)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.game.TiledLayer import TiledLayer
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker


