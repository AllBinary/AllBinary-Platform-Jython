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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class HackRotationSpriteIndexedAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("sprite", None)
        vars(self).setdefault("image", None)

    def _init_fields(self):
        if "sprite" not in vars(self): self.sprite = None
        if "image" not in vars(self): self.image = None
    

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
    

    def paintFrame(self, g, frame, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.setFrame(frame)
        self.paintXY(g, x, y)
    

    def paintXY(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(x, y)
        self.paint(g)
    

    def paint(self, g):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.paint(g)
    

    def nextRotation(self):
        self.sprite.nextFrame()
    

    def previousRotation(self):
        self.sprite.prevFrame()
    

    def getSize(self):
        return self.sprite.getRawFrameCount()
    

    def setFrame(self, frame):
        self.sprite.setFrame(frame)
    

    def getFrame(self):
        return self.sprite.getFrame()
    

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


