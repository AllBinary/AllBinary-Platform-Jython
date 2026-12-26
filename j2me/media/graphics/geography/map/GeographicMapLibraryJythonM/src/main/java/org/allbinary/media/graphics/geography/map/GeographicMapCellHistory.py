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

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


class GeographicMapCellHistory(UpdateMyFontInterface):
    NULL_GEOGRPAHIC_MAP_HISTORY_ARRAY = [None] * (0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.animation.text.TextAnimation import TextAnimation
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
        self.logUtil = LogUtil.getInstance()
        self.booleanFactory = BooleanFactory.getInstance()
        if "list_" not in vars(self): self.list_ = None
        if "visitedList" not in vars(self): self.visitedList = None
        self.MISSED_INFO = "Missed"
        self.animation = TextAnimation(self.MISSED_INFO, AnimationBehavior.getInstance())
        self.myFontProcessor = UpdateMyFontProcessor(self)
        if "totalVisited" not in vars(self): self.totalVisited = 0
        self.halfWidth = 0
        self.fontHeight = 0
        self.RED = int(BasicColorFactory.getInstance().RED)
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        GeographicMapCellHistory._init_fields(self)
        self.list_ = BasicArrayListD()
        self.visitedList = BasicArrayListD()
        self.init()
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
        font = graphics.getFont()
        self.fontHeight = font.getHeight()
        self.myFontProcessor = MyFontProcessor.getInstance()
    

    def getTotalVisited(self):
        return self.totalVisited
    

    def getTotalNotVisited(self):
        return (_jw if [_jw for _jw in (self.getSize() - self.totalVisited,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    def getSize(self):
        return self.list_.size()
    

    @java_hints(list_="BasicArrayList")
    def trackAll(self, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        size = list_.size()
        self.list_.ensureCapacity(size)
        self.visitedList.ensureCapacity(size)
        geographicMapCellPosition = None
        for index in range(0, size):
            geographicMapCellPosition = list_.get(index)
            self.track(geographicMapCellPosition)
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def track(self, geographicMapCellPosition):
        if not (self.list_.contains(geographicMapCellPosition)):
            self.list_.add(geographicMapCellPosition)
            self.visitedList.add(self.booleanFactory.FALSE)
    

    def getTracked(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
    

    def getVisited(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.visitedList
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def getAfterIfNotLast(self, geographicMapCellPosition):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        localList = self.list_
        index = localList.indexOf(geographicMapCellPosition)
        if localList.size() > (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return localList.get((_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        return geographicMapCellPosition
    

    def getFirstUnvisited(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        localList = self.list_
        localVisitedList = self.visitedList
        size = localVisitedList.size()
        value = None
        for index in range(0, size):
            value = self.visitedList.get(index)
            if java_box_same(value, self.booleanFactory.FALSE):
                return localList.get(index)
        return localList.get(0)
    

    def getFirstUnvisitedIndex(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        localVisitedList = self.visitedList
        size = localVisitedList.size()
        value = None
        for index in range(0, size):
            value = self.visitedList.get(index)
            if java_box_same(value, self.booleanFactory.FALSE):
                return index
        return 0
    

    @java_hints(pathList="BasicArrayList")
    def getInPathButNotTracked(self, pathList):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        inPathButNotTrackedList = BasicArrayListD()
        localList = self.list_
        size = pathList.size()
        geographicMapCellPosition = None
        for index in range(0, size):
            geographicMapCellPosition = pathList.get(index)
            if not (localList.contains(geographicMapCellPosition)):
                inPathButNotTrackedList.add(geographicMapCellPosition)
        return inPathButNotTrackedList
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def isVisited(self, geographicMapCellPosition):
        index = self.list_.indexOf(geographicMapCellPosition)
        if index != -1:
            value = self.visitedList.get(index)
            if java_box_same(value, self.booleanFactory.TRUE):
                return True
        else:
            pass
        return False
    

    @java_hints(geographicMapCellPosition="GeographicMapCellPosition")
    def visit(self, geographicMapCellPosition):
        index = self.list_.indexOf(geographicMapCellPosition)
        value = None
        if index != -1:
            value = self.visitedList.get(index)
            TRUE = self.booleanFactory.TRUE
            if not java_box_same(value, TRUE):
                self.visitedList.set(index, TRUE)
                self.totalVisited = self.totalVisited + 1 if self.totalVisited != 2147483647 else -2147483648
                return True
        else:
            pass
        return False
    

    # throws Exception
    def isAllVisited(self):
        if self.totalVisited == (_jw if [_jw for _jw in (self.getSize() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        else:
            return False
    

    # throws Exception
    def isAllVisited2(self):
        if self.totalVisited == self.getSize():
            return True
        else:
            return False
    

    # throws Exception
    @java_hints(basicDecimal="BasicDecimal")
    def isPortionVisited(self, basicDecimal):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        size = self.getSize()
        numberRequired = java_idiv((((((size) << ((basicDecimal.getScaledFactor()) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)), int(basicDecimal.getUnscaled()))
        numberNotVisited = (_jw if [_jw for _jw in (self.getSize() - 1 - self.totalVisited,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if (_jw if [_jw for _jw in (size - numberNotVisited,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) > numberRequired:
            return True
        else:
            return False
    

    # throws Exception
    def reset(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        localVisitedList = self.visitedList
        localFalseBoolean = self.booleanFactory.FALSE
        size = localVisitedList.size()
        for index in range((_jw if [_jw for _jw in (size - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            localVisitedList.set(index, localFalseBoolean)
        self.totalVisited = 0
    

    @java_hints(graphics="Graphics", tiledLayer="AllBinaryTiledLayer", point="GPoint")
    def paintNotVisitedRelativeToPoint(self, graphics, tiledLayer, point):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
        from ab.org.allbinary.graphics.GPoint import GPoint
        x = point.getX() - tiledLayer.getXP()
        y = point.getY() - tiledLayer.getYP()
        if self.halfWidth == 0:
            self.halfWidth = (graphics.getFont().stringWidth(self.MISSED_INFO) >> 1)
        height = (_jw if [_jw for _jw in (2 * self.fontHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.animation.paintXY(graphics, (_jw if [_jw for _jw in (x + self.halfWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + (height),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    @java_hints(graphics="Graphics", geographicMapInterface="BasicGeographicMap")
    def paintNotVisited(self, graphics, geographicMapInterface):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            self.myFontProcessor.process(graphics)
            graphics.setColor(self.RED)
            localVisitedList = self.visitedList
            size = localVisitedList.size()
            geographicMapCellPosition = None
            isCellVisitedBoolean = None
            index = size
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                geographicMapCellPosition = self.list_.get(index)
                isCellVisitedBoolean = localVisitedList.get(index)
                if not (isCellVisitedBoolean):
                    self.paintNotVisitedRelativeToPoint(graphics, geographicMapInterface.getAllBinaryTiledLayer(), geographicMapCellPosition.getPoint())
        except Exception as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, "paintNotVisited", e)
    

    def init(self):
        self.list_.clear()
        self.visitedList.clear()
        self.totalVisited = 0
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.text.TextAnimation import TextAnimation
# from org.allbinary.game.layer.AllBinaryTiledLayer import AllBinaryTiledLayer
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.font.MyFontProcessor import MyFontProcessor
# from org.allbinary.graphics.font.UpdateMyFontProcessor import UpdateMyFontProcessor
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


