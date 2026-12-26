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
# package org.allbinary.physics.movement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.physics.movement.MovementInterface import MovementInterface


class Movement(MovementInterface):
    

    def __init__(self):
        pass
    

    @java_hints(speedBasicDecimal="BasicDecimal", angle="int", otherAngle="int")
    def init(self, speedBasicDecimal, angle, otherAngle):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        pass
    

    # throws Exception
    @java_hints(layer="AllBinaryGameLayer")
    def process(self, layer):
        from ab.org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
        pass
    

    def stop(self):
        pass
# from org.allbinary.game.layer.AllBinaryGameLayer import AllBinaryGameLayer
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


