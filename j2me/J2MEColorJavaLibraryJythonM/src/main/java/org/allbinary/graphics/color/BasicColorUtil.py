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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicColorUtil(object):
    instance = None

    def _init_fields(self):
        self.ZERO_ARRAY = [None] * (0)
        self.ALPHA = (0xFF000000 - 0x100000000)
        self.isAlpha = True
        self.ffOpaque = True

    def __init__(self):
        BasicColorUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicColorUtil.instance
    

    @java_hints(red="int", green="int", blue="int")
    def getRGB(self, red, green, blue):
        value = 0
        if self.isAlpha:
            if self.ffOpaque:
                value = self.ALPHA
        value = (((((red) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | value
        value = (((((green) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) | value
        value = blue | value
        return value
    

    @java_hints(alphaValue="int", r="int", g="int", b="int")
    def getARGB(self, alphaValue, r, g, b):
        return (_jw if [_jw for _jw in (((((((alphaValue) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & self.ALPHA) + ((((((r) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x00FF0000) + ((((((g) << ((8) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & 0x0000FF00) + (b & 0x000000FF),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(alphaValue="int", color="int")
    def get(self, alphaValue, color):
        return (_jw if [_jw for _jw in (((((((alphaValue) << ((24) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)) & self.ALPHA) + color,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(color="int")
    def invert(self, color):
        return ((_jw if [_jw for _jw in (0xFFFFFF - color,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)) | self.ALPHA


def _BasicColorUtil_instance():
    return BasicColorUtil()

lazy_static(BasicColorUtil, "instance", _BasicColorUtil_instance)

