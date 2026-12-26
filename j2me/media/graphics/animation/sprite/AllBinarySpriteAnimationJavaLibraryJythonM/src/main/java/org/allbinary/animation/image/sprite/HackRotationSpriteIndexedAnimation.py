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
# package org.allbinary.animation.image.sprite

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class HackRotationSpriteIndexedAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("sprite", None)
        vars(self).setdefault("image", None)

    def _init_fields(self):
        if "sprite" not in vars(self): self.sprite = None
        if "image" not in vars(self): self.image = None
    

    @java_hints(sprite="Sprite", image="Image", angleInfo="AngleInfo", animationBehavior="AnimationBehavior")
    def __init__(self, sprite, image, angleInfo, animationBehavior):
        HackRotationSpriteIndexedAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(HackRotationSpriteIndexedAnimation, self).__init__(angleInfo, CircularIndexUtil.createInstance(java_divide(360, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)
        HackRotationSpriteIndexedAnimation._init_fields(self)
        self.sprite = sprite
        self.image = image
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    @java_hints(g="Graphics", frame="int", x="int", y="int")
    def paintFrame(self, g, frame, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.setFrame(frame)
        self.paintXY(g, x, y)
    

    @java_hints(g="Graphics", x="int", y="int")
    def paintXY(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(x, y)
        self.paint(g)
    

    @java_hints(g="Graphics")
    def paint(self, g):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.paint(g)
    

    def nextRotation(self):
        self.sprite.nextFrame()
    

    def previousRotation(self):
        self.sprite.prevFrame()
    

    def getSize(self):
        return self.sprite.getRawFrameCount()
    

    @java_hints(frame="int")
    def setFrame(self, frame):
        self.sprite.setFrame(frame)
    

    def getFrame(self):
        return self.sprite.getFrame()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


