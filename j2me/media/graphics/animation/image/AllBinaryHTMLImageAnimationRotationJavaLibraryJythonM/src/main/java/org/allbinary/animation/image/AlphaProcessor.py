# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.animation.image.AlphaBaseProcessor import AlphaBaseProcessor


@java_inherited_overloads
class AlphaProcessor(AlphaBaseProcessor):
    instanceC = None

    def __init__(self):
        super(AlphaProcessor, self).__init__()
    

    @staticmethod
    def getInstance():
        return AlphaProcessor.instanceC
    

    @java_hints(imageModifierUtil="ImageModifierUtil", originalImage="Image", imageToShow="Image", alpha="int")
    def setAlpha(self, imageModifierUtil, originalImage, imageToShow, alpha):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        imageModifierUtil.setAlpha3(imageToShow, alpha)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil


def _AlphaProcessor_instanceC():
    return AlphaProcessor()

lazy_static(AlphaProcessor, "instanceC", _AlphaProcessor_instanceC)

