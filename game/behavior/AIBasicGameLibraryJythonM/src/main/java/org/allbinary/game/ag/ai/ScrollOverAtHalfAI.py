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
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class ScrollOverAtHalfAI(BasicAI):
    

    @java_hints(ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, ownerLayerInterface, gameInput):
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(ScrollOverAtHalfAI, self).__init__(ownerLayerInterface, gameInput)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        ownerLayerInterface = self.getOwnerLayerInterface()
        x = ownerLayerInterface.getXP()
        y = ownerLayerInterface.getYP()
        halfWidth = ownerLayerInterface.getHalfWidth()
        halfHeight = ownerLayerInterface.getHalfHeight()
        displayInfo = DisplayInfoSingleton.getInstance()
        if x > displayInfo.getLastWidth() - halfWidth:
            ownerLayerInterface.setPosition((_jw if [_jw for _jw in (halfWidth + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, ownerLayerInterface.getZP())
        if y > displayInfo.getLastHeight() - halfHeight:
            ownerLayerInterface.setPosition(x, (_jw if [_jw for _jw in (halfHeight + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), ownerLayerInterface.getZP())
        if x < (_jw if [_jw for _jw in (-halfWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            ownerLayerInterface.setPosition(displayInfo.getLastWidth() - halfWidth, y, ownerLayerInterface.getZP())
        if y < (_jw if [_jw for _jw in (-halfHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            ownerLayerInterface.setPosition(x, displayInfo.getLastHeight() - halfHeight, ownerLayerInterface.getZP())
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


