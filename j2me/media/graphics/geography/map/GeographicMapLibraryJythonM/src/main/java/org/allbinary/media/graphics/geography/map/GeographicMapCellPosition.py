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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.graphics.CellPosition import CellPosition


@java_inherited_overloads
class GeographicMapCellPosition(CellPosition):
    def _java_defaults(self):
        vars(self).setdefault("point", None)
        vars(self).setdefault("midPoint", None)

    def _init_fields(self):
        if "point" not in vars(self): self.point = None
        if "midPoint" not in vars(self): self.midPoint = None
    

    def __init__(self, column, row, columns, rows, width, height):
        GeographicMapCellPosition._java_defaults(self)
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        super(GeographicMapCellPosition, self).__init__(column, row, columns, rows)
        GeographicMapCellPosition._init_fields(self)
        x = self.getColumn() * width
        y = self.getRow() * height
        pointFactory = PointFactory.getInstance()
        self.point = pointFactory.createXY(x, y)
        self.midPoint = pointFactory.createXY(x + (int(width) >> (int(1) & 31)), y + (int(height) >> (int(1) & 31)))
    

    def getPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.point
    

    def getMidPoint(self):
        from ab.org.allbinary.graphics.GPoint import GPoint
        return self.midPoint
    

    def setMidPoint(self, midPoint):
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.midPoint = midPoint
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory


