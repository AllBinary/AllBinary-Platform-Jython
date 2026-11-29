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

from ab.org.allbinary.logic.util.cache.CacheableInterface import CacheableInterface


class ColorCacheable(CacheableInterface):

    def _init_fields(self):
        if "key" not in vars(self): self.key = None
        if "color" not in vars(self): self.color = None
    

    def __init__(self, key):
        ColorCacheable._init_fields(self)
        self.key = key
        self.color = Color(int((key)))
    

    def getKey(self):
        return self.key
    

    def getColor(self):
        return self.color
    

    def setColor(self, color):
        self.color = color
# from java.awt.Color import Color


