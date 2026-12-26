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
# package org.allbinary.game.layer.special

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.layer.special.SpecialGameInputProcessor import SpecialGameInputProcessor


@java_inherited_overloads
class SpecialAnalogRightTriggerGameInputProcessor(SpecialGameInputProcessor):
    

    @java_hints(collidableDestroyableDamageableLayer="CollidableDestroyableDamageableLayer")
    def __init__(self, collidableDestroyableDamageableLayer):
        super(SpecialAnalogRightTriggerGameInputProcessor, self).__init__(collidableDestroyableDamageableLayer)
    

    # throws Exception
    @java_hints(allbinaryLayerManager="AllBinaryLayerManager", gameKeyEvent="GameKeyEvent", yAnalogValue="int")
    def processAnalog(self, allbinaryLayerManager, gameKeyEvent, yAnalogValue):
        from ab.org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        self.collidableDestroyableDamageableLayer.rightTrigger(allbinaryLayerManager, gameKeyEvent, yAnalogValue)
# from org.allbinary.game.input.event.GameKeyEvent import GameKeyEvent
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


