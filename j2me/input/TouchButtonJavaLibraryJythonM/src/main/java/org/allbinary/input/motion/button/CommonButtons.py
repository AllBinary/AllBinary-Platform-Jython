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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommonButtons(object):
    instance = None

    def _init_fields(self):
        if "STANDARD_BUTTON_SIZE" not in vars(self): self.STANDARD_BUTTON_SIZE = 0
        if "NORMAL_BUTTON" not in vars(self): self.NORMAL_BUTTON = None
        if "LARGE_BUTTON" not in vars(self): self.LARGE_BUTTON = None
    

    @staticmethod
    def getInstance():
        return CommonButtons.instance
    

    def __init__(self):
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        CommonButtons._init_fields(self)
        displayInfo = DisplayInfoSingleton.getInstance()
        commonButtonSize = 128
        while commonButtonSize > 64:
            totalColumns = java_divide(displayInfo.getLastWidth(), commonButtonSize)
            totalRows = java_divide(displayInfo.getLastHeight(), commonButtonSize)
            max = totalColumns
            if totalRows > max:
                max = totalRows
            if max > 9:
                break
            commonButtonSize = int(commonButtonSize) >> (int(1) & 31)
        self.STANDARD_BUTTON_SIZE = commonButtonSize
        self.NORMAL_BUTTON = Rectangle(PointFactory.getInstance().ZERO_ZERO, self.STANDARD_BUTTON_SIZE, self.STANDARD_BUTTON_SIZE)
        self.LARGE_BUTTON = Rectangle(PointFactory.getInstance().ZERO_ZERO, ((((self.STANDARD_BUTTON_SIZE) << ((1) & 31)) + 0x80000000) % 0x100000000 - 0x80000000), ((((self.STANDARD_BUTTON_SIZE) << ((1) & 31)) + 0x80000000) % 0x100000000 - 0x80000000))
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


def _CommonButtons_instance():
    return CommonButtons()

lazy_static(CommonButtons, "instance", _CommonButtons_instance)

