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



class ImageModifierUtil(object):

    def _init_fields(self):
        from ab.android.graphics.Paint import Paint
        self.paint = Paint(Paint.ANTI_ALIAS_FLAG)

    def __init__(self):
        ImageModifierUtil._init_fields(self)
    

    @staticmethod
    def getInstanceOrCreate():
        return ImageModifierUtil()
    

    def setColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.android.graphics.PorterDuff import PorterDuff
        from ab.android.graphics.PorterDuffColorFilter import PorterDuffColorFilter
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.paint.setColorFilter(PorterDuffColorFilter(int(basicColor), PorterDuff.Mode.SRC_IN))
    

    def changeColor(self, unusedOriginalImage, image, imageIndex, basicColor):
        from ab.android.graphics.PorterDuff import PorterDuff
        from ab.android.graphics.PorterDuffColorFilter import PorterDuffColorFilter
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.paint.setColorFilter(PorterDuffColorFilter(int(basicColor), PorterDuff.Mode.SRC_IN))
    

    def setAlpha(self, originalImage, image, imageIndex, alphaInt):
        from ab.javax.microedition.lcdui.Image import Image
        if alphaInt != self.paint.getAlpha():
            self.paint.setAlpha(alphaInt)
    

    def getImageArray(self, originalImageArray):
        from ab.javax.microedition.lcdui.Image import Image
        return originalImageArray
    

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


