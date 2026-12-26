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
# package org.allbinary.game.ag.ai.scroller

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class TimedFireAI(BasicAI):
    TIME = None
    def _java_defaults(self):
        vars(self).setdefault("maxFireDelayTimeHelper", None)
        vars(self).setdefault("delay", 0)

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.maxFireDelayTimeHelper = TimeDelayHelper(0)
        if "delay" not in vars(self): self.delay = 0
    

    @java_hints(delay="int", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, delay, ownerLayerInterface, gameInput):
        TimedFireAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(TimedFireAI, self).__init__(ownerLayerInterface, gameInput)
        TimedFireAI._init_fields(self)
        self.delay = delay
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        timeFiredInterface = self.getOwnerLayerInterface()
        if self.maxFireDelayTimeHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime) and timeFiredInterface.getLastFireTime() + self.maxFireDelayTimeHelper.delay < self.maxFireDelayTimeHelper.getStartTime():
            java_super_call(super(TimedFireAI, self), "processKeyAI", Canvas.KEY_NUM1)
            self.maxFireDelayTimeHelper.delay = self.delay
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


def _TimedFireAI_TIME():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(1)

lazy_static(TimedFireAI, "TIME", _TimedFireAI_TIME)

