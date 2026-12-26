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
# package org.allbinary.media.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class ImageModifierUtil(object):

    def _init_fields(self):
        from ab.android.graphics.Paint import Paint
        self.paint = Paint(Paint.ANTI_ALIAS_FLAG)

    def __init__(self):
        ImageModifierUtil._init_fields(self)
    

    @staticmethod
    def getInstanceOrCreate():
        return ImageModifierUtil()
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
    def setColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.android.graphics.PorterDuff import PorterDuff
        from ab.android.graphics.PorterDuffColorFilter import PorterDuffColorFilter
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.paint.setColorFilter(PorterDuffColorFilter(int(basicColor), PorterDuff.Mode.SRC_IN))
    

    @java_hints(unusedOriginalImage="Image", image="Image", imageIndex="int", basicColor="BasicColor")
    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.android.graphics.PorterDuff import PorterDuff
        from ab.android.graphics.PorterDuffColorFilter import PorterDuffColorFilter
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.paint.setColorFilter(PorterDuffColorFilter(int(basicColor), PorterDuff.Mode.SRC_IN))
    

    @java_hints(originalImage="Image", image="Image", imageIndex="int", alphaInt="int")
    def setAlpha(self, originalImage, image, imageIndex, alphaInt):
        from ab.javax.microedition.lcdui.Image import Image
        if alphaInt != self.paint.getAlpha():
            self.paint.setAlpha(alphaInt)
    

    @java_hints(originalImageArray="list[Image]")
    def getImageArray(self, originalImageArray):
        from ab.javax.microedition.lcdui.Image import Image
        return originalImageArray
    

    @java_hints(imageArray="list[Image]", index="int", image="Image")
    def handleImage(self, imageArray, index, image):
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    def reset(self):
        pass
# from android.graphics.Paint import Paint
# from android.graphics.PorterDuff import PorterDuff
# from android.graphics.PorterDuffColorFilter import PorterDuffColorFilter
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.graphics.color.BasicColor import BasicColor


