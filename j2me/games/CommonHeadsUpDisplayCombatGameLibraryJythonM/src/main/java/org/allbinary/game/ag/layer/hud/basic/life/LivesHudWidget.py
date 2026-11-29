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
# package org.allbinary.game.ag.layer.hud.basic.life

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud
from ab.org.allbinary.graphics.paint.PaintableInterface import PaintableInterface


@java_inherited_overloads
class LivesHudWidget(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicHud, PaintableInterface))
    def _java_defaults(self):
        vars(self).setdefault("lifeInterface", None)
        vars(self).setdefault("xArray", None)
        vars(self).setdefault("animationInterface", None)

    def _init_fields(self):
        if "lifeInterface" not in vars(self): self.lifeInterface = None
        if "xArray" not in vars(self): self.xArray = None
        if "animationInterface" not in vars(self): self.animationInterface = None
    

    def __init__(self, animationInterface, lifeInterface, location, direction):
        LivesHudWidget._java_defaults(self)
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.game.ag.life.Life import Life
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        super(LivesHudWidget, self).__init__(location, direction, 2, BasicColorFactory.getInstance().WHITE)
        LivesHudWidget._init_fields(self)
        self.lifeInterface = lifeInterface
        size = int(self.getLifeInterface().getMaxlives())
        self.xArray = [0] * (size)
        self.animationInterface = animationInterface
        self.updateMaxWidth = self.lifeInterface.getMaxlives() * 16
        self.updateMaxHeight = 16
    

    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        java_super_call(super(LivesHudWidget, self), "updateMeasurement", graphics)
        maxLives = int(self.getLifeInterface().getMaxlives())
        for index in range(0, maxLives):
            self.xArray[index] = self.getX() + (index * 16)
    

    def onDisplayChangeEvent(self, displayChangeEvent):
        from ab.org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent
        java_super_call(super(LivesHudWidget, self), "onDisplayChangeEvent", displayChangeEvent)
        self.myFontProcessor = self.updateMyFontProcessor
    

    def setX(self, x):
        java_super_call(super(LivesHudWidget, self), "setX", x)
        self.myFontProcessor = self.updateMyFontProcessor
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        index = int(self.getLifeInterface().get())
        while True:
            index = index - 1
            if not (index >= 0): break
            self.animationInterface.paintXY(graphics, self.xArray[index], self.getY())
    

    def paintThreed(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getLifeInterface(self):
        from ab.org.allbinary.game.ag.life.Life import Life
        return self.lifeInterface
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.game.ag.life.Life import Life
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.displayable.event.DisplayChangeEvent import DisplayChangeEvent


