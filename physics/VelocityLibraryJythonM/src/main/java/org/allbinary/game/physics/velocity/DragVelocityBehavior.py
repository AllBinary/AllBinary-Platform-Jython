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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.physics.velocity.VelocityBehaviorBase import VelocityBehaviorBase


@java_inherited_overloads
class DragVelocityBehavior(VelocityBehaviorBase):
    instance = None

    def __init__(self):
        super(DragVelocityBehavior, self).__init__()
    

    @java_hints(velocityProperties="BasicVelocityProperties", nominator="int", denominator="int")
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
    

    @java_hints(velocityProperties="BasicVelocityProperties", nominator="int", denominator="int")
    def reduceX(self, velocityProperties, nominator, denominator):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        basicDecimal = velocityProperties.getVelocityXBasicDecimalP()
        if basicDecimal.getUnscaled() != 0:
            basicDecimal.multiplyint(nominator)
            basicDecimal.divideint(denominator)
    

    @java_hints(velocityProperties="BasicVelocityProperties", nominator="int", denominator="int")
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

