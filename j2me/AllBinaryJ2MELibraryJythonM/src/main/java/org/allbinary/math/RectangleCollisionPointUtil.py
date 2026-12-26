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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class RectangleCollisionPointUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(rectX1="int", rectY1="int", rectX2="int", rectY2="int", list_="BasicArrayList")
    def allPointsInside(rectX1, rectY1, rectX2, rectY2, list_):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        point = None
        index = list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            point = list_.objectArray[index]
            if not (rectangleCollisionUtil.isInside(rectX1, rectY1, rectX2, rectY2, point.getX(), point.getY())):
                return False
        return True
    

    @staticmethod
    @java_hints(rectX1="int", rectY1="int", rectX2="int", rectY2="int", list_="BasicArrayList", xCellSize="int", yCellSize="int")
    def allPointsInsideCell(rectX1, rectY1, rectX2, rectY2, list_, xCellSize, yCellSize):
        from ab.org.allbinary.math.RectangleCollisionUtil import RectangleCollisionUtil
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        rectangleCollisionUtil = RectangleCollisionUtil.getInstance()
        point = None
        index = list_.size()
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            point = list_.objectArray[index]
            if not (rectangleCollisionUtil.isInside(rectX1, rectY1, rectX2, rectY2, point.getX() * xCellSize, point.getY() * yCellSize)):
                return False
        return True
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.util.BasicArrayList import BasicArrayList


