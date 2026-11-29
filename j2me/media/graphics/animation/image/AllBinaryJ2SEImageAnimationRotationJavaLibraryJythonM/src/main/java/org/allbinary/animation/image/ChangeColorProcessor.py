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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.animation.image.ModifierBaseProcessor import ModifierBaseProcessor


@java_inherited_overloads
class ChangeColorProcessor(ModifierBaseProcessor):
    instanceC = None

    def __init__(self):
        super(ChangeColorProcessor, self).__init__()
    

    @staticmethod
    def getInstance():
        return ChangeColorProcessor.instanceC
    

    def updateColor(self, imageModifierUtil, originalImage, imageToShow, index, basicColor):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil
        imageModifierUtil.changeColor(originalImage, imageToShow, index, basicColor)
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.media.image.ImageModifierUtil import ImageModifierUtil


def _ChangeColorProcessor_instanceC():
    return ChangeColorProcessor()

lazy_static(ChangeColorProcessor, "instanceC", _ChangeColorProcessor_instanceC)

