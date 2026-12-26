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
# package org.allbinary.game.ag.layer.hud.basic.health

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud
from ab.org.allbinary.game.health.HealthListenerInterface import HealthListenerInterface
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


@java_inherited_overloads
class HealthHudWidget(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicHud, PaintableInterface, HealthListenerInterface))
    def _java_defaults(self):
        vars(self).setdefault("healthScale", 0)
        vars(self).setdefault("animationInterface", None)
        vars(self).setdefault("healthInterface", None)
        vars(self).setdefault("max", 0)
        vars(self).setdefault("xArray", None)
        vars(self).setdefault("gameTickTimeDelayHelper", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("slowBeatTimeDelayHelper", None)
        vars(self).setdefault("mediumBeatTimeDelayHelper", None)
        vars(self).setdefault("fastBeatTimeDelayHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.NoTimeDelayHelper import NoTimeDelayHelper
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        if "healthScale" not in vars(self): self.healthScale = 0
        if "animationInterface" not in vars(self): self.animationInterface = None
        if "healthInterface" not in vars(self): self.healthInterface = None
        if "max" not in vars(self): self.max = 0
        if "xArray" not in vars(self): self.xArray = None
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.timeDelayHelper = NoTimeDelayHelper.SINGLETON
        self.slowBeatTimeDelayHelper = TimeDelayHelper(1280)
        self.mediumBeatTimeDelayHelper = TimeDelayHelper(640)
        self.fastBeatTimeDelayHelper = TimeDelayHelper(320)
    

    @java_hints(animationInterface="Animation", healthInterface="Health", location="int", direction="int")
    def __init__(self, animationInterface, healthInterface, location, direction):
        HealthHudWidget._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.health.Health import Health
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        super(HealthHudWidget, self).__init__(location, direction, 2, BasicColorFactory.getInstance().WHITE)
        HealthHudWidget._init_fields(self)
        self.animationInterface = animationInterface
        self.healthInterface = healthInterface
        self.healthInterface.addListener(self)
        self.healthScale = (java_divide(self.healthInterface.getMaxHealth(), 6)) + 1
        self.onHealthChange()
        self.updateMaxWidth = healthInterface.getMaxHealth() * 16
        self.updateMaxHeight = 16
        self.xArray = [0] * (30)
        self.update()
    

    def update(self):
        if self.xArray is not None:
            for index in range(0, len(self.xArray)):
                self.xArray.__setitem__(index, self.getX() + ((_jw if [_jw for _jw in (index * 16,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)))
    

    @java_hints(x="int")
    def setX(self, x):
        java_super_call(super(HealthHudWidget, self), "setX", x)
        self.update()
    

    def onHealthChange(self):
        from ab.org.allbinary.time.NoTimeDelayHelper import NoTimeDelayHelper
        self.max = (java_divide(self.healthInterface.getHealth(), self.healthScale))
        self.timeDelayHelper = NoTimeDelayHelper.SINGLETON
        if self.max <= 1 and java_predicate(self.healthInterface, "isAlive"):
            self.max = 1
            if self.healthScale - self.healthInterface.getHealth() > java_idiv(((_jw if [_jw for _jw in (self.healthScale * 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)), 3):
                self.timeDelayHelper = self.slowBeatTimeDelayHelper
            elif self.healthScale - self.healthInterface.getHealth() > java_idiv(self.healthScale, 3):
                self.timeDelayHelper = self.mediumBeatTimeDelayHelper
            else:
                self.timeDelayHelper = self.fastBeatTimeDelayHelper
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        for index in range(0, self.max):
            if self.timeDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime):
                self.animationInterface.paintXY(graphics, self.xArray[index], self.getY())
    

    @java_hints(graphics="Graphics")
    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.health.Health import Health
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.NoTimeDelayHelper import NoTimeDelayHelper
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


