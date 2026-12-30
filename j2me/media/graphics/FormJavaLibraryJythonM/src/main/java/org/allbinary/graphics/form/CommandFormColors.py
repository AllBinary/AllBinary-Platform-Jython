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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CommandFormColors(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        self.textBasicColor = BasicColorFactory.getInstance().NULL_COLOR
        self.buttonBasicColor = BasicColorFactory.getInstance().NULL_COLOR
        self.selectedButtonBasicColor = BasicColorFactory.getInstance().NULL_COLOR
    

    @staticmethod
    def getInstance():
        return CommandFormColors.instance
    

    def __init__(self):
        CommandFormColors._init_fields(self)
    

    @java_hints(textBasicColor="BasicColor", buttonBasicColor="BasicColor", selectedButtonBasicColor="BasicColor")
    def set(self, textBasicColor, buttonBasicColor, selectedButtonBasicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.textBasicColor = textBasicColor
        self.buttonBasicColor = buttonBasicColor
        self.selectedButtonBasicColor = selectedButtonBasicColor
    

    def isSet(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        return self.textBasicColor is not BasicColorFactory.getInstance().NULL_COLOR
    

    def getTextBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.textBasicColor
    

    def getButtonBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.buttonBasicColor
    

    def getSelectedButtonBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.selectedButtonBasicColor
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory


def _CommandFormColors_instance():
    return CommandFormColors()

lazy_static(CommandFormColors, "instance", _CommandFormColors_instance)

