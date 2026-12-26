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
# package org.allbinary.game.ag.ai.tactical

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class LurchAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("currentRelativeAngle", 0)
        vars(self).setdefault("currentSpeed", 0)

    def _init_fields(self):
        self.currentRelativeAngle = 0
        if "currentSpeed" not in vars(self): self.currentSpeed = 0
    

    @java_hints(ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, ownerLayerInterface, gameInput):
        LurchAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(LurchAI, self).__init__(ownerLayerInterface, gameInput)
        LurchAI._init_fields(self)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.currentSpeed == -1:
            self.currentSpeed = 5
        else:
            self.currentSpeed = -1
        ownerLayerInterface = self.getOwnerLayerInterface()
        x = ownerLayerInterface.getXP()
        if ownerLayerInterface.getXP() - self.currentSpeed <= 0:
            self.reverse()
            self.drop()
        if ownerLayerInterface.getX2() + self.currentSpeed > DisplayInfoSingleton.getInstance().getLastWidth():
            self.reverse()
            self.accelerate()
            self.drop()
        if self.currentRelativeAngle == 0:
            x = (_jw if [_jw for _jw in (x + self.currentSpeed,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        elif self.currentRelativeAngle == 180:
            x = (_jw if [_jw for _jw in (x - self.currentSpeed,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        ownerLayerInterface.setPosition(x, ownerLayerInterface.getYP(), ownerLayerInterface.getZP())
        if self.currentRelativeAngle == 0:
            java_super_call(super(LurchAI, self), "processKeyAI", Canvas.KEY_NUM0)
        elif self.currentRelativeAngle == 180:
            java_super_call(super(LurchAI, self), "processKeyAI", Canvas.KEY_POUND)
    

    def reverse(self):
        if self.currentRelativeAngle == 180:
            self.currentRelativeAngle = 0
        elif self.currentRelativeAngle == 0:
            self.currentRelativeAngle = 180
    

    def accelerate(self):
        if self.currentSpeed < 20:
            self.currentSpeed = self.currentSpeed + 1 if self.currentSpeed != 2147483647 else -2147483648
    

    def drop(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        ownerLayerInterface = self.getOwnerLayerInterface()
        y = ownerLayerInterface.getYP()
        if ownerLayerInterface.getY2() + ownerLayerInterface.getHeight() > DisplayInfoSingleton.getInstance().getLastHeight():
            y = 0
        else:
            y += ownerLayerInterface.getHeight() + 1
        ownerLayerInterface.setPosition(ownerLayerInterface.getXP(), y, ownerLayerInterface.getZP())
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


