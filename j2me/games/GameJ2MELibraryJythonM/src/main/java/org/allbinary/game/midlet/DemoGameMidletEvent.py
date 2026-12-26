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
# package org.allbinary.game.midlet

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject


@java_inherited_overloads
class DemoGameMidletEvent(AllBinaryEventObject):
    def _java_defaults(self):
        vars(self).setdefault("demoGameMidletState", None)

    def _init_fields(self):
        if "demoGameMidletState" not in vars(self): self.demoGameMidletState = None
    

    @java_hints(anyType="object", demoGameMidletState="DemoGameMidletState")
    def __init__(self, anyType, demoGameMidletState):
        DemoGameMidletEvent._java_defaults(self)
        super(DemoGameMidletEvent, self).__init__(anyType)
        DemoGameMidletEvent._init_fields(self)
        self.demoGameMidletState = demoGameMidletState
    

    @java_hints(anyType="object")
    def init(self, anyType):
        self.setSource(anyType)
    

    @java_hints(demoGameMidletState="DemoGameMidletState")
    def setDemoGameMidletState(self, demoGameMidletState):
        self.demoGameMidletState = demoGameMidletState
    

    def getDemoGameMidletState(self):
        return self.demoGameMidletState


