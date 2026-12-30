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
# package org.allbinary.game.combat.damage

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters


@java_inherited_overloads
class AnimationDamageFloaters(DamageFloaters):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("layerInterface", None)
        vars(self).setdefault("animationInterfaceArray", None)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "layerInterface" not in vars(self): self.layerInterface = None
        if "animationInterfaceArray" not in vars(self): self.animationInterfaceArray = None
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    @java_hints(layerInterface="AllBinaryLayer", animationInterfaceArray="list[IndexedAnimation]", dx="int", dy="int")
    def __init__(self, layerInterface, animationInterfaceArray, dx, dy):
        AnimationDamageFloaters._java_defaults(self)
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(AnimationDamageFloaters, self).__init__()
        AnimationDamageFloaters._init_fields(self)
        self.animationInterfaceArray = animationInterfaceArray
        for index in range((_jw if [_jw for _jw in (len(self.animationInterfaceArray) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.animationInterfaceArray[index].setFrame(self.animationInterfaceArray[index].getSize() - 1)
        self.layerInterface = layerInterface
        self.circularIndexUtil = CircularIndexUtil.createInstance(len(self.animationInterfaceArray))
        self.dx = dx
        self.dy = dy
    

    @java_hints(damage="int")
    def add(self, damage):
        i = self.circularIndexUtil.getIndex()
        self.animationInterfaceArray[i].setFrame(0)
        self.circularIndexUtil.next()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        try:
            viewPosition = self.layerInterface.getViewPosition()
            x = viewPosition.getX()
            y = viewPosition.getY()
            for index in range(0, len(self.animationInterfaceArray)):
                animationInterface = self.animationInterfaceArray[index]
                if animationInterface.getFrame() < animationInterface.getAnimationSize() - 1:
                    delta = animationInterface.getFrame() * 20
                    animationInterface.paintXY(graphics, (_jw if [_jw for _jw in (x + self.dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y - delta + self.dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    animationInterface.nextFrame()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            canvasStrings = CanvasStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, canvasStrings.PAINT, e)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
# from org.allbinary.view.ViewPosition import ViewPosition
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


