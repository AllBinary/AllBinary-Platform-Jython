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
# package org.allbinary.graphics.pipeline

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class BasicGraphicsPipeline(object):

    def _init_fields(self):
        from ab.org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable
        if "pointBasicArrayList" not in vars(self): self.pointBasicArrayList = None
        self.noDecimalTrigTable = NoDecimalTrigTable.getInstance()
    

    @java_hints(points="BasicArrayList")
    def __init__(self, points):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        BasicGraphicsPipeline._init_fields(self)
        self.pointBasicArrayList = points
    

    @java_hints(points="BasicArrayList")
    def setInitMatrix(self, points):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.pointBasicArrayList = points
    

    def createMatrix(self):
        pass
    

    # throws Exception
    @java_hints(x="int", y="int")
    def translate(self, x, y):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        newBasicArrayList = BasicArrayListD()
        size = self.pointBasicArrayList.size()
        pointFactory = PointFactory.getInstance()
        secondPoint = None
        for index in range(0, size):
            secondPoint = self.pointBasicArrayList.objectArray[index]
            if secondPoint.getX() != 1000:
                newBasicArrayList.add(pointFactory.createXY(secondPoint.getX() + x, secondPoint.getY() + y))
            else:
                newBasicArrayList.add(secondPoint)
        self.pointBasicArrayList = newBasicArrayList
    

    # throws Exception
    @java_hints(angle="Angle")
    def rotateToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.rotate(int(angle.getValue()))
    

    # throws Exception
    @java_hints(angle="int")
    def rotate(self, angle):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        newBasicArrayList = BasicArrayListD()
        secondPoint = None
        y = 0
        secondX = 0
        secondY = 0
        point = None
        pointFactory = PointFactory.getInstance()
        size = self.pointBasicArrayList.size()
        sin = 0
        cos = 0
        for index in range(0, size):
            secondPoint = self.pointBasicArrayList.objectArray[index]
            if secondPoint.getX() != 1000:
                sin = self.noDecimalTrigTable.sin(angle)
                cos = self.noDecimalTrigTable.cos(angle)
                y = secondPoint.getY() * sin
                secondX = (secondPoint.getX() * cos) - y
                secondY = (secondPoint.getX() * sin) + (secondPoint.getY() * cos)
                point = pointFactory.createXY(java_idiv((_jw if [_jw for _jw in (secondX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 10000), java_idiv((_jw if [_jw for _jw in (secondY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 10000))
                newBasicArrayList.add(point)
            else:
                newBasicArrayList.add(secondPoint)
        self.pointBasicArrayList = newBasicArrayList
    

    # throws Exception
    @java_hints(width="int")
    def mirror(self, width):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        pointFactory = PointFactory.getInstance()
        halfWidth = (int(width) >> (int(1) & 31))
        newBasicArrayList = BasicArrayListD()
        secondPoint = None
        newX = 0
        point = None
        size = self.pointBasicArrayList.size()
        for index in range(0, size):
            secondPoint = self.pointBasicArrayList.objectArray[index]
            if secondPoint.getX() != 1000:
                newX = 0
                if secondPoint.getX() > halfWidth:
                    newX = halfWidth - (secondPoint.getX() - halfWidth)
                else:
                    newX = halfWidth + (halfWidth - secondPoint.getX())
                point = pointFactory.createXY(newX, secondPoint.getY())
                newBasicArrayList.add(point)
            else:
                newBasicArrayList.add(secondPoint)
        self.pointBasicArrayList = newBasicArrayList
    

    def getMatrix(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.pointBasicArrayList
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.NoDecimalTrigTable import NoDecimalTrigTable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


