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
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class SpriteIndexedAnimationFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BaseImageAnimationFactory, ProceduralAnimationInterfaceFactoryInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationFactorySpriteScaleUtil", None)
        vars(self).setdefault("basicColorArray", None)

    def _init_fields(self):
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        from ab.org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
        self.animationFactorySpriteScaleUtil = AnimationFactorySpriteScaleUtil.getInstance()
        self.basicColorArray = BasicColorUtil.getInstance().ZERO_ARRAY
    

    # throws Exception
    @staticmethod
    def createCWHDXY(image, basicColorArray, width, height, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return SpriteIndexedAnimationFactory(image, basicColorArray, PrimitiveIntUtil.getArrayInstance(), width, height, dx, dy, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    def createCWH(image, basicColorArray, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        spriteIndexedAnimationFactory = SpriteIndexedAnimationFactory(image, basicColorArray, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
        spriteIndexedAnimationFactory.initHWH()
        return spriteIndexedAnimationFactory
    

    # throws Exception
    @staticmethod
    def createWH(image, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return SpriteIndexedAnimationFactory(image, BasicColorUtil.getInstance().ZERO_ARRAY, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
    

    def __init__(self, image, basicColorArray, sequenceArray, width, height, dx, dy, animationBehaviorFactory):
        SpriteIndexedAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(SpriteIndexedAnimationFactory, self).__init__(image, sequenceArray, width, height, dx, dy, animationBehaviorFactory)
        SpriteIndexedAnimationFactory._init_fields(self)
        self.basicColorArray = basicColorArray
    

    def initHWH(self):
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        self.animationFactoryInitializationVisitor.dx = -self.animationFactoryInitializationVisitor.width >> 2
        self.animationFactoryInitializationVisitor.dy = -self.animationFactoryInitializationVisitor.height >> 2
        if java_predicate(AndroidUtil, "isAndroid"):
            self.animationFactoryInitializationVisitor.dx += 3
    

    # throws Exception
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.sprite.SpriteIndexedAnimation import SpriteIndexedAnimation
        from ab.org.allbinary.animation.image.sprite.AdjustedSpriteIndexedAnimation import AdjustedSpriteIndexedAnimation
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.Animation import Animation
        sprite = self.animationFactorySpriteScaleUtil.createImage(self.getImage(), self.animationFactoryInitializationVisitor.width, self.animationFactoryInitializationVisitor.height, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            return AdjustedSpriteIndexedAnimation(sprite, self.getImage(), self.basicColorArray, self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return SpriteIndexedAnimation(sprite, self.getImage(), self.basicColorArray, self.animationBehaviorFactory.getOrCreateInstance())
    

    # throws Exception
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        return self.getInstance(0)
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
# from org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


