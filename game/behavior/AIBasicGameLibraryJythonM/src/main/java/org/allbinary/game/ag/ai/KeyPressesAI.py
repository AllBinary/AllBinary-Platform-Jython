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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class KeyPressesAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("on", False)
        vars(self).setdefault("keys", None)

    def _init_fields(self):
        self.on = True
        if "keys" not in vars(self): self.keys = None
    

    def __init__(self, hashtable, ownerLayerInterface, gameInput):
        KeyPressesAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        super(KeyPressesAI, self).__init__(ownerLayerInterface, gameInput)
        KeyPressesAI._init_fields(self)
        self.keys = [None] * (hashtable.size())
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        size = len(objectArray)
        for index in range(0, size):
            self.keys[index] = hashtable.get(objectArray[index])
    

    # throws Exception
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.on:
            for index in range(0, len(self.keys)):
                java_super_call(super(KeyPressesAI, self), "processKeyAI", int(self.keys[index]))
    

    # throws Exception
    def toggle(self):
        if java_predicate(self, "isOn"):
            self.setOn(False)
        else:
            self.setOn(True)
    

    # throws Exception
    def disable(self):
        self.setOn(False)
    

    # throws Exception
    def enable(self):
        self.setOn(True)
    

    def setOn(self, on):
        self.on = on
    

    def isOn(self):
        return self.on
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.allbinary.util.ABHashtable import ABHashtable


