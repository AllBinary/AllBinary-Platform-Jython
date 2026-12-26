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
# package org.allbinary.graphics.color

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class ColorCacheable(CacheableInterface):

    def _init_fields(self):
        if "key" not in vars(self): self.key = None
        if "color" not in vars(self): self.color = None
    

    @java_hints(key="object")
    def __init__(self, key):
        ColorCacheable._init_fields(self)
        self.key = key
        self.color = Color(int((key)))
    

    def getKey(self):
        return self.key
    

    def getColor(self):
        return self.color
    

    @java_hints(color="Color")
    def setColor(self, color):
        self.color = color
# from java.awt.Color import Color


