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
# package org.allbinary.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide


class BaseGameStatistics(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
        from ab.org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeDelayHelper = TimeDelayHelper(2147483647)
        self.updateDelayHelper = TimeDelayHelper(2000)
        if "totalRefreshes" not in vars(self): self.totalRefreshes = 0
        if "totalFrames" not in vars(self): self.totalFrames = 0
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.DEFAULT_SCALE_FACTOR = ScaleFactorFactory.getInstance().DEFAULT_SCALE_FACTOR
        self.NOT = "Not enough Time to Calculate"
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.STRING_ARRAY = [" Total Time: ", self.EMPTY_STRING, " Total Frames: ", self.EMPTY_STRING, " Frames/10 Sec: ", self.EMPTY_STRING, " Total Paints: ", self.EMPTY_STRING, " Paints/10 Sec: ", self.EMPTY_STRING]
        self.SPACE_CHAR = ' '
        self.PLUS_CHAR = '+'
        self.X_CHAR = 'X'
        self.CHAR_ARRAY = [['F', 'r', 'a', 'm', 'e', 's', '/', '1', '0', ' ', 'S', 'e', 'c', ':'], ['X', 'X'], ['P', 'a', 'i', 'n', 't', 's', '/', '1', '0', ' ', 'S', 'e', 'c', ':'], ['X', 'X']]
        self.primitiveLongSingleton = PrimitiveLongSingleton.getInstance()
    

    def __init__(self):
        BaseGameStatistics._init_fields(self)
    

    def init(self):
        self.timeDelayHelper.setStartTimeTNT()
        self.totalRefreshes = 0
        self.totalFrames = 0
    

    def add(self, string):
        pass
    

    def process(self):
        pass
    

    def nextFrame(self):
        self.totalFrames += 1
    

    def nextRefresh(self):
        self.totalRefreshes += 1
    

    def getRefreshRate(self):
        elapsed = self.timeDelayHelper.getElapsed(self.gameTickTimeDelayHelper.startTime)
        if elapsed > 1:
            time = ((int((int(self.totalRefreshes / (int(elapsed) >> (int(self.DEFAULT_SCALE_FACTOR) & 63))))) + 32768) % 65536 - 32768)
            return time
        else:
            return 0
    

    def getTimeDelayHelper(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.timeDelayHelper
    

    def to2DCharArray(self):
        totalTime = self.timeDelayHelper.getElapsed(self.gameTickTimeDelayHelper.startTime)
        totalTime = (int(totalTime) >> (int(self.DEFAULT_SCALE_FACTOR) & 63))
        if totalTime > 0 and self.updateDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            framesPerSec = (int(self.totalFrames / totalTime))
            if framesPerSec < 10:
                self.CHAR_ARRAY[1][0] = self.SPACE_CHAR
                self.CHAR_ARRAY[1][1] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[framesPerSec]
            elif framesPerSec < 100:
                tens = int(framesPerSec / 10)
                removeTens = tens * 10
                self.CHAR_ARRAY[1][0] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[tens]
                self.CHAR_ARRAY[1][1] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[framesPerSec - removeTens]
            else:
                self.CHAR_ARRAY[1][0] = self.PLUS_CHAR
                self.CHAR_ARRAY[1][1] = self.PLUS_CHAR
            refreshesPerSec = (int(self.totalRefreshes / totalTime))
            if refreshesPerSec < 10:
                self.CHAR_ARRAY[3][0] = self.X_CHAR
                self.CHAR_ARRAY[3][1] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[refreshesPerSec]
            elif refreshesPerSec < 100:
                tens = int(refreshesPerSec / 10)
                removeTens = tens * 10
                self.CHAR_ARRAY[3][0] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[int(refreshesPerSec / 10)]
                self.CHAR_ARRAY[3][1] = self.primitiveLongSingleton.NUMBER_CHAR_ARRAY[refreshesPerSec - removeTens]
            else:
                self.CHAR_ARRAY[3][0] = self.PLUS_CHAR
                self.CHAR_ARRAY[3][1] = self.PLUS_CHAR
        return self.CHAR_ARRAY
    

    def toStringArray(self):
        totalTime = self.timeDelayHelper.getElapsed(self.gameTickTimeDelayHelper.startTime)
        totalTime = (int(totalTime / 10000))
        if totalTime > 0:
            self.STRING_ARRAY[1] = unicode(totalTime)
            self.STRING_ARRAY[3] = unicode(self.totalFrames)
            self.STRING_ARRAY[5] = unicode(int(self.totalFrames / totalTime))
            self.STRING_ARRAY[7] = unicode(self.totalRefreshes)
            self.STRING_ARRAY[9] = unicode(int(self.totalRefreshes / totalTime))
        else:
            string = self.EMPTY_STRING
            self.STRING_ARRAY[1] = string
            self.STRING_ARRAY[3] = string
            self.STRING_ARRAY[5] = string
            self.STRING_ARRAY[7] = string
            self.STRING_ARRAY[9] = string
        return self.STRING_ARRAY
    

    def toStringAt(self, totalTime):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        stringBuffer = StringMaker()
        stringBuffer.append(self.STRING_ARRAY[0])
        stringBuffer.appendlong(totalTime)
        stringBuffer.append(self.STRING_ARRAY[2])
        stringBuffer.appendlong(self.totalFrames)
        stringBuffer.append(self.STRING_ARRAY[4])
        stringBuffer.appendlong(int(self.totalFrames / totalTime))
        if self.totalRefreshes > 0:
            stringBuffer.append(self.STRING_ARRAY[6])
            stringBuffer.appendlong(self.totalRefreshes)
            stringBuffer.append(self.STRING_ARRAY[8])
            stringBuffer.appendlong(int(self.totalRefreshes / totalTime))
            stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
        return unicode(stringBuffer)
    

    def toString(self):
        totalTime = self.timeDelayHelper.getElapsed(self.gameTickTimeDelayHelper.startTime)
        totalTime = (int(totalTime / 1000))
        if totalTime > 0:
            return self.toStringAt(totalTime)
        else:
            return self.NOT

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
# from org.allbinary.logic.math.ScaleFactorFactory import ScaleFactorFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


