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
# package org.allbinary.math

from __future__ import absolute_import, division, print_function, unicode_literals



class RectangleCollisionPointUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    def allPointsInside(rectX1, rectY1, rectX2, rectY2, list_):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        point = None
        index = list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            point = list_.objectArray[index]
            if not (rectangleCollisionUtil.isInside(rectX1, rectY1, rectX2, rectY2, point.getX(), point.getY())):
                return False
        return True
    

    @staticmethod
    def allPointsInsideCell(rectX1, rectY1, rectX2, rectY2, list_, xCellSize, yCellSize):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        point = None
        index = list_.size()
        while True:
            index = index - 1
            if not (index >= 0): break
            point = list_.objectArray[index]
            if not (rectangleCollisionUtil.isInside(rectX1, rectY1, rectX2, rectY2, point.getX() * xCellSize, point.getY() * yCellSize)):
                return False
        return True
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.util.BasicArrayList import BasicArrayList


