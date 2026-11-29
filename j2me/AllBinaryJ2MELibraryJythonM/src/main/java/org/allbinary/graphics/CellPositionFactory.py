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
# package org.allbinary.graphics

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CellPositionFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.NONE = CellPosition(-1, -1, -1, -1)
        self.cellPositionArray = [[None] * (0) for _ in range(0)]
        if "columns" not in vars(self): self.columns = 0
        if "rows" not in vars(self): self.rows = 0
    

    @staticmethod
    def getInstance():
        return CellPositionFactory.SINGLETON
    

    def __init__(self):
        CellPositionFactory._init_fields(self)
    

    def init(self, columns, rows):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append("Init: columns: ")
        stringBuffer.appendint(columns)
        stringBuffer.append(" rows: ")
        stringBuffer.appendint(rows)
        self.logUtil.putF(unicode(stringBuffer), self, commonStrings.INIT)
        self.cellPositionArray = [[None] * (rows) for _ in range(columns)]
        self.columns = columns
        self.rows = rows
        for column in range(0, columns):
            for row in range(0, rows):
                self.createInstance(column, row)
    

    def getInstanceColRow(self, i_column, i_row):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            return self.cellPositionArray[i_column][i_row]
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(unicode(StringMaker().append("columns: ").appendint(self.getColumns()).append(" rows: ").appendint(self.getRows()).append(" col: ").appendint(i_column).append(" row: ").appendint(i_row)), self, commonStrings.GET_INSTANCE, e)
            return self.NONE
    

    def createInstance(self, i_column, i_row):
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        cellPositionCanBeNull = self.cellPositionArray[i_column][i_row]
        if cellPositionCanBeNull is None:
            cellPositionCanBeNull = CellPosition(i_column, i_row, self.columns, self.rows)
            self.cellPositionArray[i_column][i_row] = cellPositionCanBeNull
        return cellPositionCanBeNull
    

    def getColumns(self):
        return self.columns
    

    def getRows(self):
        return self.rows
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.graphics.CellPosition import CellPosition


def _CellPositionFactory_SINGLETON():
    return CellPositionFactory()

lazy_static(CellPositionFactory, "SINGLETON", _CellPositionFactory_SINGLETON)

