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
from ab.org.allbinary.game.ag.ai.tactical.LurchAI import LurchAI


@java_inherited_overloads
class LurchRotationAI(LurchAI):
    def _java_defaults(self):
        vars(self).setdefault("rotationAnimationInterface", None)

    def _init_fields(self):
        if "rotationAnimationInterface" not in vars(self): self.rotationAnimationInterface = None
    

    def __init__(self, ownerLayerInterface, gameInput):
        LurchRotationAI._java_defaults(self)
        from ab.org.allbinary.animation.RotationAnimationInterfaceCompositeInterface import RotationAnimationInterfaceCompositeInterface
        from ab.org.allbinary.game.input.GameInput import GameInput
        from ab.org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
        super(LurchRotationAI, self).__init__(ownerLayerInterface, gameInput)
        LurchRotationAI._init_fields(self)
        rotationAnimationInterfaceCompositeInterface = self.getOwnerLayerInterface()
        self.rotationAnimationInterface = rotationAnimationInterfaceCompositeInterface.getRotationAnimationInterface()
        self.update()
    

    def reverse(self):
        java_super_call(super(LurchRotationAI, self), "reverse")
        self.update()
    

    def update(self):
        from ab.org.allbinary.animation.RotationAnimationInterface import RotationAnimationInterface
        from ab.org.allbinary.animation.RotationAnimationInterfaceCompositeInterface import RotationAnimationInterfaceCompositeInterface
        from ab.org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo
        if self.currentRelativeAngle == 0:
            rotationAnimationInterface = self.rotationAnimationInterface
            angleIncrementInfo = rotationAnimationInterface.getAngleInfoP().getAngleIncrementInfo()
            rotationAnimationInterfaceCompositeInterface = self.getOwnerLayerInterface()
            rotationAnimationInterfaceCompositeInterface.setFrame(int(angleIncrementInfo.RIGHT_FRAME))
        elif self.currentRelativeAngle == 180:
            rotationAnimationInterface = self.rotationAnimationInterface
            angleIncrementInfo = rotationAnimationInterface.getAngleInfoP().getAngleIncrementInfo()
            rotationAnimationInterfaceCompositeInterface = self.getOwnerLayerInterface()
            rotationAnimationInterfaceCompositeInterface.setFrame(int(angleIncrementInfo.LEFT_FRAME))
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.RotationAnimationInterface import RotationAnimationInterface
# from org.allbinary.animation.RotationAnimationInterfaceCompositeInterface import RotationAnimationInterfaceCompositeInterface
# from org.allbinary.game.input.GameInput import GameInput
# from org.allbinary.layer.AllBinaryLayer import AllBinaryLayer
# from org.allbinary.math.AngleIncrementInfo import AngleIncrementInfo


