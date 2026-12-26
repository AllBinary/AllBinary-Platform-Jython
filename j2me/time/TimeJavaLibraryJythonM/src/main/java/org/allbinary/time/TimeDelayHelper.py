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
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class TimeDelayHelper(object):

    def _init_fields(self):
        self.startTime = -1
        self.elapsedTimeAtPause = -9223372036854775808
        if "delay" not in vars(self): self.delay = 0
    

    @java_hints(delay="int")
    def __init__(self, delay):
        TimeDelayHelper._init_fields(self)
        self.delay = delay
        self.setStartTimeTNT()
    

    def isTimeTNT(self):
        currentTime = int(time.time() * 1000)
        if (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    @java_hints(delay="int")
    def isTimeSinceTNT(self, delay):
        currentTime = int(time.time() * 1000)
        if (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > delay:
            self.startTime = currentTime
            return True
        return False
    

    @java_hints(currentTime="long")
    def isTime(self, currentTime):
        if (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    @java_hints(currentTime="long")
    def isTimeWithoutReset(self, currentTime):
        if (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > self.delay:
            return True
        return False
    

    @java_hints(delay="int", currentTime="long")
    def isTimeSince(self, delay, currentTime):
        if (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) > self.delay:
            self.startTime = currentTime
            return True
        return False
    

    def getElapsedTNT(self):
        return int(time.time() * 1000) - self.startTime
    

    @java_hints(currentTime="long")
    def getElapsed(self, currentTime):
        return (_jw if [_jw for _jw in (currentTime - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
    

    @java_hints(currentTime="long", time="long")
    def isElapsed(self, currentTime, time):
        if self.getElapsed(currentTime) > time:
            return True
        else:
            return False
    

    @java_hints(time="long")
    def isElapsedTNT(self, time):
        if self.getElapsedTNT() > time:
            return True
        else:
            return False
    

    @java_hints(startTime="long")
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
    

    @java_hints(currentTime="long")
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


