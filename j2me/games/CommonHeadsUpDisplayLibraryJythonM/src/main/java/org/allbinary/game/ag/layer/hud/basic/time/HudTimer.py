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
# package org.allbinary.game.ag.layer.hud.basic.time

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class HudTimer(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        self.startTime = -1
        if "hundredthTime" not in vars(self): self.hundredthTime = 0
        if "maxTime" not in vars(self): self.maxTime = 0
        if "modifier" not in vars(self): self.modifier = 0
        self.hundrethsString = PrimitiveLongSingleton.getInstance().ZERO
        self.totalDigits = 1
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
        self.MAX = ['L', 'O', 'L']
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
    

    @java_hints(maxTime="int")
    def __init__(self, maxTime):
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        HudTimer._init_fields(self)
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(maxTime)
        self.maxTime = maxTime
    

    def start(self):
        self.hundredthTime = 0
        self.startTime = self.gameTickTimeDelayHelper.startTime
    

    def get(self):
        return self.hundredthTime
    

    def update(self):
        lastLowerTime = self.hundredthTime
        currentTime = ((_jw if [_jw for _jw in ((self.modifier + self.gameTickTimeDelayHelper.startTime) - self.startTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))
        if currentTime < 0:
            currentTime = 0
        self.hundredthTime = java_ldiv(currentTime, 100)
        if self.hundredthTime >= self.maxTime:
            if self.startTime > 0:
                self.hundrethsString = self.MAX
        elif lastLowerTime != self.hundredthTime:
            self.hundrethsString = self.primitiveLongUtil.getCharArray((_jw if [_jw for _jw in (self.hundredthTime,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            self.totalDigits = self.primitiveLongUtil.getCurrentTotalDigits()
    

    @java_hints(value="int")
    def reduce(self, value):
        self.modifier = (_jw if [_jw for _jw in (self.modifier - value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
    

    @java_hints(value="int")
    def add(self, value):
        self.modifier = (_jw if [_jw for _jw in (self.modifier + value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)
    

    def getTimeChars(self):
        return self.hundrethsString
    

    def getCurrentTotalDigits(self):
        return self.totalDigits
# from org.allbinary.logic.math.PrimitiveLongSingleton import PrimitiveLongSingleton
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory


