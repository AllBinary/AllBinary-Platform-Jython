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
# package org.allbinary.game.physics.velocity

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.physics.velocity.VelocityBehaviorBase import VelocityBehaviorBase


@java_inherited_overloads
class DragVelocityBehavior(VelocityBehaviorBase):
    instance = None

    def __init__(self):
        super(DragVelocityBehavior, self).__init__()
    

    def reduce(self, velocityProperties, nominator, denominator):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        if velocityProperties.getVelocityXBasicDecimalP().getUnscaled() != 0:
            basicDecimal = velocityProperties.getVelocityXBasicDecimalP()
            basicDecimal.multiplyint(nominator)
            basicDecimal.divideint(denominator)
        if velocityProperties.getVelocityYBasicDecimalP().getUnscaled() != 0:
            basicDecimal = velocityProperties.getVelocityYBasicDecimalP()
            basicDecimal.multiplyint(nominator)
            basicDecimal.divideint(denominator)
    

    def reduceX(self, velocityProperties, nominator, denominator):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        basicDecimal = velocityProperties.getVelocityXBasicDecimalP()
        if basicDecimal.getUnscaled() != 0:
            basicDecimal.multiplyint(nominator)
            basicDecimal.divideint(denominator)
    

    def reduceY(self, velocityProperties, nominator, denominator):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        if velocityProperties.getVelocityYBasicDecimalP().getUnscaled() != 0:
            basicDecimal = velocityProperties.getVelocityYBasicDecimalP()
            basicDecimal.multiplyint(nominator)
            basicDecimal.divideint(denominator)
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


def _DragVelocityBehavior_instance():
    return DragVelocityBehavior()

lazy_static(DragVelocityBehavior, "instance", _DragVelocityBehavior_instance)

