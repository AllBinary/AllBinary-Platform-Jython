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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.bounds.BoundsVisitorInterface import BoundsVisitorInterface


class ReverseVelocityBoundsVisitor(BoundsVisitorInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        if "velocityInterface" not in vars(self): self.velocityInterface = None
        if "layerInterface" not in vars(self): self.layerInterface = None
    

    @java_hints(layerInterface="LayerInterface")
    def __init__(self, layerInterface):
        from ab.org.allbinary.game.physics.velocity.VelocityInterface import VelocityInterface
        from ab.org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
        from ab.org.allbinary.layer.LayerInterface import LayerInterface
        ReverseVelocityBoundsVisitor._init_fields(self)
        self.layerInterface = layerInterface
        velocityInterfaceCompositeInterface = layerInterface
        self.velocityInterface = velocityInterfaceCompositeInterface.getVelocityProperties()
    

    def getX(self):
        return self.layerInterface.getXP()
    

    def getY(self):
        return self.layerInterface.getYP()
    

    def minX(self):
        if self.velocityInterface.getVelocityXBasicDecimalP().getUnscaled() < 0:
            self.velocityInterface.getVelocityXBasicDecimalP().multiplyint(-1)
    

    def maxX(self):
        if self.velocityInterface.getVelocityXBasicDecimalP().getUnscaled() > 0:
            self.velocityInterface.getVelocityXBasicDecimalP().multiplyint(-1)
    

    def minY(self):
        if self.velocityInterface.getVelocityYBasicDecimalP().getUnscaled() < 0:
            self.velocityInterface.getVelocityYBasicDecimalP().multiplyint(-1)
    

    def maxY(self):
        if self.velocityInterface.getVelocityYBasicDecimalP().getUnscaled() > 0:
            self.velocityInterface.getVelocityYBasicDecimalP().multiplyint(-1)
# from org.allbinary.game.physics.velocity.VelocityInterface import VelocityInterface
# from org.allbinary.game.physics.velocity.VelocityInterfaceCompositeInterface import VelocityInterfaceCompositeInterface
# from org.allbinary.layer.LayerInterface import LayerInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil


