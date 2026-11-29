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



class BasicGeographicMapCellPositionFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "geographicMapCellPositionArray" not in vars(self): self.geographicMapCellPositionArray = None
        if "geographicMapInterface" not in vars(self): self.geographicMapInterface = None
        if "geographicMapCellPositionFactoryInterface" not in vars(self): self.geographicMapCellPositionFactoryInterface = None
        if "columns" not in vars(self): self.columns = 0
        if "rows" not in vars(self): self.rows = 0
        if "tiledLayer" not in vars(self): self.tiledLayer = None
    

    def __init__(self, geographicMapInterface):
        BasicGeographicMapCellPositionFactory._init_fields(self)
        self.geographicMapInterface = geographicMapInterface
        self.geographicMapCellPositionFactoryInterface = self.geographicMapInterface.getGeographicMapCellPositionFactoryInterface()
        self.tiledLayer = self.geographicMapInterface.getAllBinaryTiledLayer()
        self.columns = self.tiledLayer.getColumns()
        self.rows = self.tiledLayer.getRows()
        self.geographicMapCellPositionArray = [[None] * (self.columns) for _ in range(self.rows)]
        self.init()
    

    # throws Exception
    def init(self):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        tiledLayer = self.tiledLayer
        columns = self.getColumns()
        rows = self.getRows()
        width = tiledLayer.getCellWidth()
        height = tiledLayer.getCellHeight()
        for column in range(0, columns):
            for row in range(0, rows):
                self.createInstance(column, row, width, height)
    

    # throws Exception
    def visit(self, geographicMapCelPositionFactoryInitVisitorInterface):
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        tiledLayer = self.tiledLayer
        columns = self.getColumns()
        rows = self.getRows()
        try:
            cellPosition = None
            for column in range(0, columns):
                for row in range(0, rows):
                    cellPosition = self.getAt(column, row)
                    geographicMapCelPositionFactoryInitVisitorInterface.visit(tiledLayer, cellPosition)
        except Exception as e:
            commonSeps = CommonSeps.getInstance()
            self.logUtil.put(unicode(StringMaker().append(commonSeps.BRACKET_OPEN).appendint(rows).append(commonSeps.BRACKET_CLOSE).append(commonSeps.BRACKET_OPEN).appendint(columns).append(commonSeps.BRACKET_CLOSE)), self, "visit", e)
            raise e
    

    # throws Exception
    def getAt(self, i_column, i_row):
        return self.geographicMapCellPositionArray[i_row][i_column]
    

    # throws Exception
    def getInstance(self, anotherMapGeographicMapCellPosition):
        return self.getAt(anotherMapGeographicMapCellPosition.getColumn(), anotherMapGeographicMapCellPosition.getRow())
    

    # throws Exception
    def createInstance(self, i_column, i_row, width, height):
        cellPositionCanBeNull = self.geographicMapCellPositionArray[i_row][i_column]
        if cellPositionCanBeNull is None:
            cellPositionCanBeNull = self.geographicMapCellPositionFactoryInterface.getInstance(self.geographicMapInterface, i_column, i_row, self.columns, self.rows, width, height)
            self.geographicMapCellPositionArray[i_row][i_column] = cellPositionCanBeNull
        return cellPositionCanBeNull
    

    def getColumns(self):
        return self.columns
    

    def getRows(self):
        return self.rows
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps


