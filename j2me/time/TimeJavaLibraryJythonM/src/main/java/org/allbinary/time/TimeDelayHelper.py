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
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals

import time


class TimeDelayHelper(object):

    def _init_fields(self):
        self.startTime = -1
        self.elapsedTimeAtPause = -9223372036854775808
        if "delay" not in vars(self): self.delay = 0
    

    def __init__(self, delay):
        TimeDelayHelper._init_fields(self)
        self.delay = delay
        self.setStartTimeTNT()
    

    def isTimeTNT(self):
        currentTime = int(time.time() * 1000)
        if currentTime - self.startTime > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    def isTimeSinceTNT(self, delay):
        currentTime = int(time.time() * 1000)
        if currentTime - self.startTime > delay:
            self.startTime = currentTime
            return True
        return False
    

    def isTime(self, currentTime):
        if currentTime - self.startTime > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    def isTimeWithoutReset(self, currentTime):
        if currentTime - self.startTime > self.delay:
            return True
        return False
    

    def isTimeSince(self, delay, currentTime):
        if currentTime - self.startTime > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    def getElapsedTNT(self):
        return int(time.time() * 1000) - self.startTime
    

    def getElapsed(self, currentTime):
        return currentTime - self.startTime
    

    def isElapsed(self, currentTime, time):
        if self.getElapsed(currentTime) > time:
            return True
        else:
            return False
    

    def isElapsedTNT(self, time):
        if self.getElapsedTNT() > time:
            return True
        else:
            return False
    

    def setStartTime(self, startTime):
        self.startTime = startTime
    

    def getStartTime(self):
        return self.startTime
    

    def setStartTimeTNT(self):
        self.startTime = int(time.time() * 1000)
    

    def pause(self):
        self.elapsedTimeAtPause = self.getElapsedTNT()
        self.startTime = 9223372036854775807
    

    def resume(self):
        if self.elapsedTimeAtPause != -9223372036854775808:
            self.startTime = int(time.time() * 1000) + self.elapsedTimeAtPause
            self.elapsedTimeAtPause = -9223372036854775808
            self.setStartTimeTNT()
            return True
        return False
    

    def toStringAt(self, currentTime):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        elapsed = self.getElapsed(currentTime)
        if elapsed > 0:
            commonLabels = CommonLabels.getInstance()
            elapsedAsString = unicode(elapsed)
            return unicode(StringMaker().append(commonLabels.START).appendlong(self.startTime).append(commonLabels.CURRENT).appendlong(currentTime).append(commonLabels.ELAPSED).append(elapsedAsString))
        else:
            return StringUtil.getInstance().EMPTY_STRING
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        currentTime = int(time.time() * 1000)
        elapsed = self.getElapsed(currentTime)
        if elapsed > 0:
            commonLabels = CommonLabels.getInstance()
            elapsedAsString = unicode(elapsed)
            return unicode(StringMaker().append(commonLabels.START).appendlong(self.startTime).append(commonLabels.CURRENT).appendlong(currentTime).append(commonLabels.ELAPSED).append(elapsedAsString))
        else:
            return StringUtil.getInstance().EMPTY_STRING

    def __str__(self):
        return self.toString()
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels


