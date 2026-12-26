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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.graphics.CellPosition import CellPosition


@java_inherited_overloads
class GeographicMapCellPosition(CellPosition):
    def _java_defaults(self):
        vars(self).setdefault("point", None)
        vars(self).setdefault("midPoint", None)

    def _init_fields(self):
        if "point" not in vars(self): self.point = None
        if "midPoint" not in vars(self): self.midPoint = None
    

    @java_hints(column="int", row="int", columns="int", rows="int", width="int", height="int")
    def __init__(self, column, row, columns, rows, width, height):
        GeographicMapCellPosition._java_defaults(self)
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        super(GeographicMapCellPosition, self).__init__(column, row, columns, rows)
        GeographicMapCellPosition._init_fields(self)
        x = self.getColumn() * width
        y = self.getRow() * height
        pointFactory = PointFactory.getInstance()
        self.point = pointFactory.createXY(x, y)
        self.midPoint = pointFactory.createXY((_jw if [_jw for _jw in (x + (int(width) >> (int(1) & 31)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + (int(height) >> (int(1) & 31)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def getPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.point
    

    def getMidPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.midPoint
    

    @java_hints(midPoint="GPoint")
    def setMidPoint(self, midPoint):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.midPoint = midPoint
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory


