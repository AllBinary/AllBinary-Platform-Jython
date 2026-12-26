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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.ImageAnimation import ImageAnimation


@java_inherited_overloads
class ImageSegmentAnimation(ImageAnimation):
    def _java_defaults(self):
        vars(self).setdefault("startX", 0)
        vars(self).setdefault("startY", 0)
        vars(self).setdefault("drawWidth", 0)
        vars(self).setdefault("drawHeight", 0)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("sequenceArray", None)

    def _init_fields(self):
        if "startX" not in vars(self): self.startX = 0
        if "startY" not in vars(self): self.startY = 0
        if "drawWidth" not in vars(self): self.drawWidth = 0
        if "drawHeight" not in vars(self): self.drawHeight = 0
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
        if "sequenceArray" not in vars(self): self.sequenceArray = None
    

    @java_hints(image="Image", sequenceArray="list[int]", animationBehavior="AnimationBehavior")
    def __init__(self, image, sequenceArray, animationBehavior):
        ImageSegmentAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(ImageSegmentAnimation, self).__init__(image, animationBehavior)
        ImageSegmentAnimation._init_fields(self)
        self.startX = 0
        self.startY = 0
        self.drawWidth = self.getImage().getWidth()
        self.drawHeight = self.getImage().getHeight()
        self.circularIndexUtil = CircularIndexUtil.createInstance(self.drawHeight)
        self.sequenceArray = sequenceArray
    

    def nextFrame(self):
        self.circularIndexUtil.next()
    

    def previousFrame(self):
        self.circularIndexUtil.previous()
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.circularIndexUtil.setIndex(index)
    

    def getFrame(self):
        return self.circularIndexUtil.getIndex()
    

    def getSize(self):
        return self.circularIndexUtil.getSize()
    

    @java_hints(sequenceArray="list[int]")
    def setSequence(self, sequenceArray):
        self.sequenceArray = sequenceArray
    

    def getSequence(self):
        return self.sequenceArray
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def getStartX(self):
        return self.startX
    

    @java_hints(startX="int")
    def setStartX(self, startX):
        self.startX = startX
    

    def getStartY(self):
        return self.startY
    

    @java_hints(startY="int")
    def setStartY(self, startY):
        self.startY = startY
    

    def getDrawWidth(self):
        return self.drawWidth
    

    @java_hints(drawWidth="int")
    def setDrawWidth(self, drawWidth):
        self.drawWidth = drawWidth
    

    def getDrawHeight(self):
        return self.drawHeight
    

    @java_hints(drawHeight="int")
    def setDrawHeight(self, drawHeight):
        self.drawHeight = drawHeight
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


