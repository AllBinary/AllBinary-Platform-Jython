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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.ai.BasicAI import BasicAI


@java_inherited_overloads
class SpinnerAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("isEven", False)
        vars(self).setdefault("direction", None)

    def _init_fields(self):
        if "isEven" not in vars(self): self.isEven = False
        if "direction" not in vars(self): self.direction = None
    

    @java_hints(direction="list[int]", ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, direction, ownerLayerInterface, gameInput):
        SpinnerAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(SpinnerAI, self).__init__(ownerLayerInterface, gameInput)
        SpinnerAI._init_fields(self)
        self.direction = direction
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        if self.isEven:
            java_super_call(super(SpinnerAI, self), "processKeyAI", self.direction[0])
            self.isEven = False
        else:
            java_super_call(super(SpinnerAI, self), "processKeyAI", Canvas.KEY_NUM1)
            self.isEven = True
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager


