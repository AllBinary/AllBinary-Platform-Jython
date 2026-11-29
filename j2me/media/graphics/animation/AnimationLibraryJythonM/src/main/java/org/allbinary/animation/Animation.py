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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.image.opengles.OpenGLSurfaceChangedInterface import OpenGLSurfaceChangedInterface
from ab.org.allbinary.animation.AnimationInterface import AnimationInterface


class Animation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(AnimationInterface, OpenGLSurfaceChangedInterface))

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil
        self.basicSetColorUtil = BasicColorSetUtil.getInstance()
        self.basicColor = BasicColorFactory.getInstance().WHITE
        if "colorP" not in vars(self): self.colorP = 0
        self.changeBasicColorP = BasicColorFactory.getInstance().NULL_COLOR
        if "changeColorP" not in vars(self): self.changeColorP = 0
        if "alphaP" not in vars(self): self.alphaP = 0
    

    def __init__(self):
        Animation._init_fields(self)
    

    def setAlpha(self, alpha):
        self.alphaP = alpha
    

    # throws Exception
    def nextFrame(self):
        pass
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.basicSetColorUtil.setBasicColorP3(graphics, self.getBasicColorP(), self.getColor())
    

    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def isThreed(self):
        return False
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.basicColor
    

    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.basicColor = basicColor
        self.colorP = int(self.basicColor)
    

    def setBackgroundBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    def getChangeBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.changeBasicColorP
    

    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.changeBasicColorP = basicColor
        self.changeColorP = int(self.changeBasicColorP)
    

    def getChangeColor(self):
        return self.changeColorP
    

    def getColor(self):
        return self.colorP
    

    def setScale(self, scaleX, scaleY):
        pass
    

    def setMaxScale(self, maxScaleX, maxScaleY):
        pass
    

    # throws Exception
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        pass
    

    def setDx(self, dx):
        pass
    

    def getDx(self):
        return 0
    

    def setDy(self, dy):
        pass
    

    def getDy(self):
        return 0
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorSetUtil import BasicColorSetUtil


