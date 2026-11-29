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


class GeographicMapDirectionUtil(object):
    instance = None

    def _init_fields(self):
        self.MESSAGE = "Cell Position should have been cached!!!"
        self.ERROR = "Error: "
        self.EQUAL = " == "
    

    @staticmethod
    def getInstance():
        return GeographicMapDirectionUtil.instance
    

    def __init__(self):
        GeographicMapDirectionUtil._init_fields(self)
    

    # throws Exception
    def getDirectionFromCellPositionToAdjacentCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if fromColumn - 1 == goColumn:
            return directionFactory.LEFT
        elif fromColumn + 1 == goColumn:
            return directionFactory.RIGHT
        elif fromRow - 1 == goRow:
            return directionFactory.UP
        elif fromRow + 1 == goRow:
            return directionFactory.DOWN
        elif fromGeographicMapCellPosition == toGeographicMapCellPosition:
            return directionFactory.NO_DIRECTION
        elif fromRow == goRow and fromColumn == goColumn:
            raise Exception(self.MESSAGE)
        return directionFactory.NOT_BORDERED_WITH
    

    # throws Exception
    def getEightDirectionFromCellPositionToAdjacentCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if fromRow == goRow:
            if fromColumn - 1 == goColumn:
                return directionFactory.LEFT
            elif fromColumn + 1 == goColumn:
                return directionFactory.RIGHT
        elif fromRow - 1 == goRow:
            if fromColumn == goColumn:
                return directionFactory.UP
            if fromColumn - 1 == goColumn:
                return directionFactory.UP_LEFT
            elif fromColumn + 1 == goColumn:
                return directionFactory.UP_RIGHT
        elif fromRow + 1 == goRow:
            if fromColumn == goColumn:
                return directionFactory.DOWN
            if fromColumn - 1 == goColumn:
                return directionFactory.DOWN_LEFT
            elif fromColumn + 1 == goColumn:
                return directionFactory.DOWN_RIGHT
        elif fromGeographicMapCellPosition == toGeographicMapCellPosition:
            return directionFactory.NO_DIRECTION
        elif fromRow == goRow and fromColumn == goColumn:
            raise Exception(self.MESSAGE)
        return directionFactory.NOT_BORDERED_WITH
    

    # throws Exception
    def getDirectionFromCellPositionToCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if fromColumn > goColumn:
            return directionFactory.LEFT
        elif fromColumn < goColumn:
            return directionFactory.RIGHT
        elif fromRow > goRow:
            return directionFactory.UP
        elif fromRow < goRow:
            return directionFactory.DOWN
        stringMaker = StringMaker()
        string = unicode(stringMaker.append(CellPosition.toStringCellPosition(fromGeographicMapCellPosition)).append(" == ").append(CellPosition.toStringCellPosition(toGeographicMapCellPosition)))
        stringMaker.delete(0, stringMaker.length())
        raise Exception(unicode(stringMaker.append("Error: ").append(string)))
    

    # throws Exception
    def getEightDirectionFromCellPositionToCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        from ab.org.allbinary.graphics.CellPosition import CellPosition
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if fromGeographicMapCellPosition == toGeographicMapCellPosition:
            return directionFactory.NO_DIRECTION
        elif fromRow == goRow:
            if fromColumn > goColumn:
                return directionFactory.LEFT
            elif fromColumn < goColumn:
                return directionFactory.RIGHT
        elif fromRow > goRow:
            if fromColumn > goColumn:
                return directionFactory.UP_LEFT
            elif fromColumn < goColumn:
                return directionFactory.UP_RIGHT
            elif fromColumn == goColumn:
                return directionFactory.UP
        elif fromRow < goRow:
            if fromColumn > goColumn:
                return directionFactory.DOWN_LEFT
            elif fromColumn < goColumn:
                return directionFactory.DOWN_RIGHT
            elif fromColumn == goColumn:
                return directionFactory.DOWN
        stringBuffer = StringMaker()
        stringBuffer.append(self.ERROR)
        stringBuffer.append(CellPosition.toStringCellPosition(fromGeographicMapCellPosition))
        stringBuffer.append(self.EQUAL)
        stringBuffer.append(CellPosition.toStringCellPosition(toGeographicMapCellPosition))
        raise Exception(unicode(stringBuffer))
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.direction.DirectionFactory import DirectionFactory
# from org.allbinary.graphics.CellPosition import CellPosition


def _GeographicMapDirectionUtil_instance():
    return GeographicMapDirectionUtil()

lazy_static(GeographicMapDirectionUtil, "instance", _GeographicMapDirectionUtil_instance)

