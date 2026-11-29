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

from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicColorUtil(object):
    instance = None

    def _init_fields(self):
        self.ZERO_ARRAY = [None] * (0)
        self.ALPHA = 0xFF000000
        self.isAlpha = True
        self.ffOpaque = True

    def __init__(self):
        BasicColorUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicColorUtil.instance
    

    def getRGB(self, red, green, blue):
        value = 0
        if self.isAlpha:
            if self.ffOpaque:
                value = self.ALPHA
        value = (((((red) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | value
        value = (((((green) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | value
        value = blue | value
        return value
    

    def getARGB(self, alphaValue, r, g, b):
        return ((((((alphaValue) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & self.ALPHA) + ((((((r) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x00FF0000) + ((((((g) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x0000FF00) + (b & 0x000000FF)
    

    def get(self, alphaValue, color):
        return ((((((alphaValue) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & self.ALPHA) + color
    

    def invert(self, color):
        return (0xFFFFFF - color) | self.ALPHA


def _BasicColorUtil_instance():
    return BasicColorUtil()

lazy_static(BasicColorUtil, "instance", _BasicColorUtil_instance)

