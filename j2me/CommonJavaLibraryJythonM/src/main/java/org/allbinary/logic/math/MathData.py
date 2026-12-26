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
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MathData(object):
    instance = None

    def _init_fields(self):
        if "EQUALS" not in vars(self): self.EQUALS = None
        self.PLUS = "+"
        self.GREATER_THAN = ">"
        if "MINUS" not in vars(self): self.MINUS = None
        if "DIVIDE" not in vars(self): self.DIVIDE = None
        if "MULTIPLY" not in vars(self): self.MULTIPLY = None
    

    @staticmethod
    def getInstance():
        return MathData.instance
    

    def __init__(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        MathData._init_fields(self)
        commonSeps = CommonSeps.getInstance()
        self.EQUALS = commonSeps.EQUALS
        self.MINUS = commonSeps.DASH
        self.DIVIDE = commonSeps.FORWARD_SLASH
        self.MULTIPLY = CommonPhoneStrings.getInstance().STAR
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps


def _MathData_instance():
    return MathData()

lazy_static(MathData, "instance", _MathData_instance)

