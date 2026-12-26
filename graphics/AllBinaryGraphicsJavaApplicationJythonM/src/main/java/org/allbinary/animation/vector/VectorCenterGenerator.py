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
# package org.allbinary.animation.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class VectorCenterGenerator(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.minX = 2147483647
        self.minY = 2147483647
        self.maxX = -2147483648
        self.maxY = -2147483648
        self.dx = 0
        self.dy = 0
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
    

    def __init__(self):
        VectorCenterGenerator._init_fields(self)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def calculate(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        graphicItemArray = hashMap.keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = hashMap.get(graphicItemArray[index])
            if item.getName() == LinesGraphicItem.getStaticName():
                self.getInstance(item.getPointsInterface().getPoints())
        self.logUtil.putF("minX: " + unicode(self.minX) + " minY: " + unicode(self.minY) + " maxX: " + unicode(self.maxX) + " maxY: " + unicode(self.maxY), self, self.commonStrings.GET_INSTANCE)
        self.setWidth((_jw if [_jw for _jw in (self.maxX - self.minX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.setHeight((_jw if [_jw for _jw in (self.maxY - self.minY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        max = self.getWidth()
        if self.getHeight() > max:
            max = self.getHeight()
        middle = java_idiv(max, 2)
        commonLabels = CommonLabels.getInstance()
        s = unicode(StringMaker().append(commonLabels.WIDTH_LABEL).appendint(self.getWidth()).append(commonLabels.HEIGHT_LABEL).appendint(self.getHeight()).append(" max: ").appendint(max).append(" middle: ").appendint(middle))
        self.logUtil.putF(s, self, self.commonStrings.GET_INSTANCE)
        currentMiddleX = (_jw if [_jw for _jw in (self.minX + java_idiv(self.getWidth(), 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        currentMiddleY = (_jw if [_jw for _jw in (self.minY + java_idiv(self.getHeight(), 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.dx = (_jw if [_jw for _jw in (middle - currentMiddleX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.dy = (_jw if [_jw for _jw in (middle - currentMiddleY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    # throws Exception
    @java_hints(hashMap="HashMap")
    def transform(self, hashMap):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
        from ab.org.allbinary.graphics.j2me.workarea.tools.Points import Points
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.calculate(hashMap)
        self.logUtil.putF(unicode(StringMaker().append(" dx: ").appendint(self.dx).append(" dy: ").appendint(self.dy)), self, self.commonStrings.GET_INSTANCE)
        graphicItemArray = hashMap.keySet().toArray()
        size = len(graphicItemArray)
        for index in range(0, size):
            item = hashMap.get(graphicItemArray[index])
            list_ = VectorCenterGenerator.translate(item.getPointsInterface().getPoints(), self.dx, self.dy)
            newPoints = Points()
            newPoints.addPoints(list_)
            item.setPointsInterface(newPoints)
    

    # throws Exception
    @java_hints(pointVector="BasicArrayList")
    def getInstance(self, pointVector):
        from ab.org.allbinary.graphics.GPoint import GPoint
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        try:
            size = pointVector.size()
            for index in range(0, size):
                point = pointVector.get(index)
                if point.getX() < self.minX:
                    self.minX = point.getX()
                if point.getX() > self.maxX:
                    self.maxX = point.getX()
                if point.getY() < self.minY:
                    self.minY = point.getY()
                if point.getY() > self.maxY:
                    self.maxY = point.getY()
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.GET_INSTANCE, e)
            raise e
    

    # throws Exception
    @staticmethod
    @java_hints(list_="BasicArrayList", x="int", y="int")
    def translate(list_, x, y):
        from ab.org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        graphicsPipe = BasicGraphicsPipeline(list_)
        graphicsPipe.createMatrix()
        graphicsPipe.translate(x, y)
        return graphicsPipe.getMatrix()
    

    def getWidth(self):
        return self.width
    

    @java_hints(width="int")
    def setWidth(self, width):
        self.width = width
    

    def getHeight(self):
        return self.height
    

    @java_hints(height="int")
    def setHeight(self, height):
        self.height = height
# from java.util.HashMap import HashMap
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.j2me.workarea.tools.GraphicItemInterface import GraphicItemInterface
# from org.allbinary.graphics.j2me.workarea.tools.LinesGraphicItem import LinesGraphicItem
# from org.allbinary.graphics.j2me.workarea.tools.Points import Points
# from org.allbinary.graphics.pipeline.BasicGraphicsPipeline import BasicGraphicsPipeline
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList


