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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.logic.math.vector.MathVector import MathVector


@java_inherited_overloads
class YAxisMathVector(MathVector):
    

    def __init__(self, magnitudeBasicDecimal, direction):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        super(YAxisMathVector, self).__init__(magnitudeBasicDecimal, direction)
        self.calculate()
    

    def getResult(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        return self.resultBasicDecimal
    

    def calculate(self):
        from ab.org.allbinary.logic.math.BasicDecimal import BasicDecimal
        result = YAxisMathVectorUtil.calculate(self.getMagnitude().getUnscaled(), self.getDirection())
        self.resultBasicDecimal = BasicDecimal(result)
# from org.allbinary.logic.math.BasicDecimal import BasicDecimal


