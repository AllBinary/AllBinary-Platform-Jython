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
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class ImageArrayAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("imageArray", None)
        vars(self).setdefault("totalFrames", 0)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.graphics.Anchor import Anchor
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.imageArray = NullImage.NULL_IMAGE_ARRAY
        if "totalFrames" not in vars(self): self.totalFrames = 0
        self.circularIndexUtil = CircularIndexUtil.NULL_CIRCULAR_INDEX_UTIL
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(imageArray="list[Image]", animationBehavior="AnimationBehavior")
    def __init__(self, imageArray, animationBehavior):
        ImageArrayAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(ImageArrayAnimation, self).__init__(animationBehavior)
        ImageArrayAnimation._init_fields(self)
        self.setImageArray(imageArray)
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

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
        return self.totalFrames
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(index="int")
    def getImage(self, index):
        from ab.javax.microedition.lcdui.Image import Image
        return self.imageArray[index]
    

    def getImageArray(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.imageArray
    

    @java_hints(imageArray="list[Image]")
    def setImageArray(self, imageArray):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        self.imageArray = imageArray
        self.totalFrames = len(imageArray)
        self.circularIndexUtil = CircularIndexUtil.createInstance(self.totalFrames)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.imageArray[self.circularIndexUtil.getIndex()], x, y, self.anchor)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


