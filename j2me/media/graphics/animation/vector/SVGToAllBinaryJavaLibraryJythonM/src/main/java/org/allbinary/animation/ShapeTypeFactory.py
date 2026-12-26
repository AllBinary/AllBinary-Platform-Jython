# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ShapeTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.KEY_LINE = "line"
        self.KEY_CIRCLE = "circle"
        self.KEY_RECTANGLE = "rectangle"
        self.KEY_RECT = "rect"
        if "LINE" not in vars(self): self.LINE = None
        if "CIRCLE" not in vars(self): self.CIRCLE = None
        if "RECTANGLE" not in vars(self): self.RECTANGLE = None
    

    @staticmethod
    def getInstance():
        return ShapeTypeFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.animation.ShapeType import ShapeType
        from ab.org.allbinary.animation.ShapeType import ShapeType
        from ab.org.allbinary.animation.ShapeType import ShapeType
        ShapeTypeFactory._init_fields(self)
        self.LINE = ShapeType(self.KEY_LINE)
        self.CIRCLE = ShapeType(self.KEY_CIRCLE)
        self.RECTANGLE = ShapeType(self.KEY_RECTANGLE)


def _ShapeTypeFactory_instance():
    return ShapeTypeFactory()

lazy_static(ShapeTypeFactory, "instance", _ShapeTypeFactory_instance)

