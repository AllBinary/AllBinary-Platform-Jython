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
class UpDownVectorAI(BasicAI):
    def _java_defaults(self):
        vars(self).setdefault("velocityInterface", None)
        vars(self).setdefault("index", 0)

    def _init_fields(self):
        if "velocityInterface" not in vars(self): self.velocityInterface = None
        self.index = 0
    

    @java_hints(ownerLayerInterface="AllBinaryLayer", gameInput="GameInput")
    def __init__(self, ownerLayerInterface, gameInput):
        UpDownVectorAI._java_defaults(self)
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(UpDownVectorAI, self).__init__(ownerLayerInterface, gameInput)
        UpDownVectorAI._init_fields(self)
        velocityInterfaceCompositeInterface = self.getOwnerLayerInterface()
        self.velocityInterface = velocityInterfaceCompositeInterface.getVelocityProperties()
        self.velocityInterface.getVelocityYBasicDecimalP().setint(0)
    

    # throws Exception
    @java_hints(allBinaryLayerManager="AllBinaryLayerManager")
    def processAI(self, allBinaryLayerManager):
        from ab.org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        y = self.getOwnerLayerInterface().getHeight() * 270
        if self.index < 5:
            basicDecimal = self.velocityInterface.getVelocityYBasicDecimalP()
            basicDecimal.setint(0)
            basicDecimal.addint(y)
            self.index = self.index + 1 if self.index != 2147483647 else -2147483648
        elif self.index < 10:
            basicDecimal = self.velocityInterface.getVelocityYBasicDecimalP()
            basicDecimal.setint(0)
            basicDecimal.subtractint(y)
            self.index = self.index + 1 if self.index != 2147483647 else -2147483648
        else:
            self.index = 0
            self.processAI(allBinaryLayerManager)
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.game.physics.velocity.BasicVelocityProperties import BasicVelocityProperties
# from org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.layer.AllBinaryLayerManager import AllBinaryLayerManager
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


