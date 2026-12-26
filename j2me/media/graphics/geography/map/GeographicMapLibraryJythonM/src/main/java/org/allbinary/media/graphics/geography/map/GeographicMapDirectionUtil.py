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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    @java_hints(fromGeographicMapCellPosition="GeographicMapCellPosition", toGeographicMapCellPosition="GeographicMapCellPosition")
    def getDirectionFromCellPositionToAdjacentCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if (_jw if [_jw for _jw in (fromColumn - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
            return directionFactory.LEFT
        elif (_jw if [_jw for _jw in (fromColumn + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
            return directionFactory.RIGHT
        elif (_jw if [_jw for _jw in (fromRow - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goRow:
            return directionFactory.UP
        elif (_jw if [_jw for _jw in (fromRow + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goRow:
            return directionFactory.DOWN
        elif fromGeographicMapCellPosition is toGeographicMapCellPosition:
            return directionFactory.NO_DIRECTION
        elif fromRow == goRow and fromColumn == goColumn:
            raise Exception(self.MESSAGE)
        return directionFactory.NOT_BORDERED_WITH
    

    # throws Exception
    @java_hints(fromGeographicMapCellPosition="GeographicMapCellPosition", toGeographicMapCellPosition="GeographicMapCellPosition")
    def getEightDirectionFromCellPositionToAdjacentCellPosition(self, fromGeographicMapCellPosition, toGeographicMapCellPosition):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.direction.DirectionFactory import DirectionFactory
        fromColumn = fromGeographicMapCellPosition.getColumn()
        fromRow = fromGeographicMapCellPosition.getRow()
        goColumn = toGeographicMapCellPosition.getColumn()
        goRow = toGeographicMapCellPosition.getRow()
        directionFactory = DirectionFactory.getInstance()
        if fromRow == goRow:
            if (_jw if [_jw for _jw in (fromColumn - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.LEFT
            elif (_jw if [_jw for _jw in (fromColumn + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.RIGHT
        elif (_jw if [_jw for _jw in (fromRow - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goRow:
            if fromColumn == goColumn:
                return directionFactory.UP
            if (_jw if [_jw for _jw in (fromColumn - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.UP_LEFT
            elif (_jw if [_jw for _jw in (fromColumn + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.UP_RIGHT
        elif (_jw if [_jw for _jw in (fromRow + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goRow:
            if fromColumn == goColumn:
                return directionFactory.DOWN
            if (_jw if [_jw for _jw in (fromColumn - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.DOWN_LEFT
            elif (_jw if [_jw for _jw in (fromColumn + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == goColumn:
                return directionFactory.DOWN_RIGHT
        elif fromGeographicMapCellPosition is toGeographicMapCellPosition:
            return directionFactory.NO_DIRECTION
        elif fromRow == goRow and fromColumn == goColumn:
            raise Exception(self.MESSAGE)
        return directionFactory.NOT_BORDERED_WITH
    

    # throws Exception
    @java_hints(fromGeographicMapCellPosition="GeographicMapCellPosition", toGeographicMapCellPosition="GeographicMapCellPosition")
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
    @java_hints(fromGeographicMapCellPosition="GeographicMapCellPosition", toGeographicMapCellPosition="GeographicMapCellPosition")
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
        if fromGeographicMapCellPosition is toGeographicMapCellPosition:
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

