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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ag.ai.KeyPressesAI import KeyPressesAI


@java_inherited_overloads
class MultiKeyPressesAI(KeyPressesAI):
    def _java_defaults(self):
        vars(self).setdefault("toggleTimeHelper", None)
        vars(self).setdefault("gameTickTimeDelayHelper", None)

    def _init_fields(self):
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.toggleTimeHelper = TimeDelayHelper(600)
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
    

    @java_hints(hashtable="ABHashtable[object, object]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        MultiKeyPressesAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(MultiKeyPressesAI, self).__init__(hashtable, ownerLayerInterface, gameInput)
        MultiKeyPressesAI._init_fields(self)
        self.update()
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        pass
    

    # throws Exception
    def update(self):
        from ab.org.allbinary.game.input.GameInput import GameInput
        gameInput = self.getGameInput()
        keys = self.keys
        size = len(keys)
        if java_predicate(self, "isOn"):
            for index in range(0, size):
                key = int(keys[index])
                if key != -1:
                    gameInput.add(self.gameKeyEventFactory.getInstanceForKey(self, key))
        else:
            for index in range(0, size):
                key = int(keys[index])
                if key != -1:
                    gameInput.addForRemoval(self.gameKeyEventFactory.getInstanceForKey(self, key))
    

    # throws Exception
    def toggle(self):
        if self.toggleTimeHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            java_super_call(super(MultiKeyPressesAI, self), "toggle")
            self.update()
    

    # throws Exception
    def disable(self):
        if self.toggleTimeHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            java_super_call(super(MultiKeyPressesAI, self), "disable")
            self.update()
    

    # throws Exception
    def enable(self):
        if self.toggleTimeHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            java_super_call(super(MultiKeyPressesAI, self), "enable")
            self.update()
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable


