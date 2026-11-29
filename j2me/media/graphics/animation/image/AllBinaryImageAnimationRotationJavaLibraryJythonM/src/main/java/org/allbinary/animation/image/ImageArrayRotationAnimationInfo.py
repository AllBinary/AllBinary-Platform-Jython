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
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals



class ImageArrayRotationAnimationInfo(object):

    def _init_fields(self):
        if "imageArray" not in vars(self): self.imageArray = None
        if "angleIncrement" not in vars(self): self.angleIncrement = 0
        if "totalAngle" not in vars(self): self.totalAngle = 0
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    def __init__(self, imageArray, angleIncrement, totalAngle, dx, dy):
        from ab.javax.microedition.lcdui.Image import Image
        ImageArrayRotationAnimationInfo._init_fields(self)
        self.imageArray = imageArray
        self.angleIncrement = angleIncrement
        self.totalAngle = totalAngle
        self.dx = dx
        self.dy = dy
    

    def setImageArray(self, imageArray):
        from ab.javax.microedition.lcdui.Image import Image
        self.imageArray = imageArray
    

    def getImageArray(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.imageArray
    

    def getAngleInfoP(self):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        return AngleInfo.getInstance(((int(self.angleIncrement) + 32768) % 65536 - 32768))
    

    def setTotalAngle(self, totalAngle):
        self.totalAngle = totalAngle
    

    def getTotalAngle(self):
        return self.totalAngle
    

    def setDx(self, dx):
        self.dx = dx
    

    def getDx(self):
        return self.dx
    

    def setDy(self, dy):
        self.dy = dy
    

    def getDy(self):
        return self.dy
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.math.AngleInfo import AngleInfo


