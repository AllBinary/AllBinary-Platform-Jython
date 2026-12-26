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
# package org.allbinary.logic.math.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.math.vector.MathVectorInterface import MathVectorInterface


class MathVector(MathVectorInterface):

    def _init_fields(self):
        if "magnitudeBasicDecimal" not in vars(self): self.magnitudeBasicDecimal = None
        if "direction" not in vars(self): self.direction = 0
        if "resultBasicDecimal" not in vars(self): self.resultBasicDecimal = None
    

    @java_hints(magnitudeBasicDecimal="BasicDecimal", direction="int")
    def __init__(self, magnitudeBasicDecimal, direction):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        MathVector._init_fields(self)
        self.magnitudeBasicDecimal = magnitudeBasicDecimal
        self.direction = direction
    

    def getMagnitude(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.magnitudeBasicDecimal
    

    def getDirection(self):
        return self.direction
    

    def getResult(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.resultBasicDecimal
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


