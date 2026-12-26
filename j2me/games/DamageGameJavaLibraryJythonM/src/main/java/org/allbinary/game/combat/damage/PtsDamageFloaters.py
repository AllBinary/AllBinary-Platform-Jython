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
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.combat.damage.DamageFloaters import DamageFloaters


@java_inherited_overloads
class PtsDamageFloaters(DamageFloaters):
    basicColorArrayIndexer = None
    def _java_defaults(self):
        vars(self).setdefault("basicSetColorUtil", None)
        vars(self).setdefault("layerInterface", None)
        vars(self).setdefault("lastDamage", None)
        vars(self).setdefault("lastDamageString", None)
        vars(self).setdefault("lastDamageStringSizeArray", None)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("primitiveLongUtil", None)
        vars(self).setdefault("myRandomFactory", None)

    def _init_fields(self):
        from ab.org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        if "layerInterface" not in vars(self): self.layerInterface = None
        self.lastDamage = [0] * (5)
        self.lastDamageString = [['\0'] * (0) for _ in range(5)]
        self.lastDamageStringSizeArray = [0] * (5)
        self.circularIndexUtil = CircularIndexUtil.createInstance(5)
        if "primitiveLongUtil" not in vars(self): self.primitiveLongUtil = None
        self.myRandomFactory = MyRandomFactory.getInstance()
    

    @java_hints(layerInterface="AllBinaryLayer")
    def __init__(self, layerInterface):
        PtsDamageFloaters._java_defaults(self)
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
        from ab.org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
        super(PtsDamageFloaters, self).__init__()
        PtsDamageFloaters._init_fields(self)
        self.primitiveLongUtil = PrimitiveLongUtil.createPowerOfTen(100000)
        self.layerInterface = layerInterface
        CHAR_ARRAY = CharArrayFactory.getInstance().getZeroCharArray()
        for index in range((_jw if [_jw for _jw in (len(self.lastDamageString) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.lastDamageString[index] = CHAR_ARRAY
    

    @java_hints(damage="int")
    def add(self, damage):
        index = self.circularIndexUtil.getIndex()
        self.lastDamage[index] = damage
        self.lastDamageString.__setitem__(index, self.primitiveLongUtil.getCharArray(self.lastDamage[index]))
        self.lastDamageStringSizeArray.__setitem__(index, self.primitiveLongUtil.getCurrentTotalDigits())
        self.circularIndexUtil.next()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.view.ViewPositionBase import ViewPositionBase
        viewPosition = self.layerInterface.getViewPosition()
        x = viewPosition.getX()
        y = viewPosition.getY()
        for index in range((_jw if [_jw for _jw in (len(self.lastDamage) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            if self.lastDamage[index] != 0:
                delta = (_jw if [_jw for _jw in (10 * (index + 2),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                self.basicSetColorUtil.setBasicColorP(graphics, PtsDamageFloaters.basicColorArrayIndexer.get())
                graphics.drawChars(self.lastDamageString[index], 0, self.lastDamageStringSizeArray[index], x - self.myRandomFactory.getNextInt(delta), (_jw if [_jw for _jw in (y - delta,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0)
                PtsDamageFloaters.basicColorArrayIndexer.next()
            self.lastDamage[index] = 0
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.rand.MyRandomFactory import MyRandomFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorArrayIndexer import BasicColorArrayIndexer
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.logic.java.character.CharArrayFactory import CharArrayFactory
# from org.allbinary.logic.math.PrimitiveLongUtil import PrimitiveLongUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
# from org.allbinary.view.ViewPosition import ViewPosition
# from org.allbinary.view.ViewPositionBase import ViewPositionBase


def _PtsDamageFloaters_basicColorArrayIndexer():
    from ab.org.allbinary.graphics.color.BasicColor import BasicColor
    from ab.org.allbinary.graphics.color.BasicColorArrayIndexer import BasicColorArrayIndexer
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    return BasicColorArrayIndexer([BasicColorFactory.getInstance().WHITE, BasicColorFactory.getInstance().RED, BasicColorFactory.getInstance().YELLOW, BasicColorFactory.getInstance().BLUE])

lazy_static(PtsDamageFloaters, "basicColorArrayIndexer", _PtsDamageFloaters_basicColorArrayIndexer)

