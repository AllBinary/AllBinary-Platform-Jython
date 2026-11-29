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
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class OneRowSpriteIndexedAnimationFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("animationFactorySpriteScaleUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
        self.animationFactorySpriteScaleUtil = AnimationFactorySpriteScaleUtil.getInstance()
    

    # throws Exception
    @staticmethod
    def createFactoryDX(image, dx, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        oneRowSpriteIndexedAnimationFactory = OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
        oneRowSpriteIndexedAnimationFactory.initW(dx)
        return oneRowSpriteIndexedAnimationFactory
    

    # throws Exception
    @staticmethod
    def createFactoryDXY(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        oneRowSpriteIndexedAnimationFactory = OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
        oneRowSpriteIndexedAnimationFactory.init(dx, dy)
        return oneRowSpriteIndexedAnimationFactory
    

    # throws Exception
    @staticmethod
    def createFactoryWH(image, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    def createFactory(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
    

    def __init__(self, image, sequenceArray, width, height, dx, dy, animationBehaviorFactory):
        OneRowSpriteIndexedAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        super(OneRowSpriteIndexedAnimationFactory, self).__init__(image, sequenceArray, width, height, dx, dy, animationBehaviorFactory)
        OneRowSpriteIndexedAnimationFactory._init_fields(self)
    

    def init(self, dx, dy):
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
    

    def initW(self, dx):
        self.init(dx, 0)
        self.animationFactoryInitializationVisitor.dx += -self.animationFactoryInitializationVisitor.width >> 2
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.sprite.SpriteIndexedAnimation import SpriteIndexedAnimation
        from ab.org.allbinary.animation.image.sprite.AdjustedSpriteIndexedAnimation import AdjustedSpriteIndexedAnimation
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        sprite = self.animationFactorySpriteScaleUtil.createImage(self.getImage(), self.animationFactoryInitializationVisitor.width, self.animationFactoryInitializationVisitor.height, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            return AdjustedSpriteIndexedAnimation(sprite, self.getImage(), BasicColorUtil.getInstance().ZERO_ARRAY, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return SpriteIndexedAnimation(sprite, self.getImage(), BasicColorUtil.getInstance().ZERO_ARRAY, self.animationBehaviorFactory.getOrCreateInstance())
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
# from org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


