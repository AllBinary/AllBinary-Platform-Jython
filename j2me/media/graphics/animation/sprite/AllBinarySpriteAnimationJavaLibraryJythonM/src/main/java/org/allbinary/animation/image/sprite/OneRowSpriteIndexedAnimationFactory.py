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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    @java_hints(image="Image", dx="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryDX(image, dx, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        oneRowSpriteIndexedAnimationFactory = OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
        oneRowSpriteIndexedAnimationFactory.initW(dx)
        return oneRowSpriteIndexedAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryDXY(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        oneRowSpriteIndexedAnimationFactory = OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
        oneRowSpriteIndexedAnimationFactory.init(dx, dy)
        return oneRowSpriteIndexedAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", width="int", height="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryWH(image, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), width, height, 0, 0, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactory(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return OneRowSpriteIndexedAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
    

    @java_hints(image="Image", sequenceArray="list[int]", width="int", height="int", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, sequenceArray, width, height, dx, dy, animationBehaviorFactory):
        OneRowSpriteIndexedAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        super(OneRowSpriteIndexedAnimationFactory, self).__init__(image, sequenceArray, width, height, dx, dy, animationBehaviorFactory)
        OneRowSpriteIndexedAnimationFactory._init_fields(self)
    

    @java_hints(dx="int", dy="int")
    def init(self, dx, dy):
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
    

    @java_hints(dx="int")
    def initW(self, dx):
        self.init(dx, 0)
        self.animationFactoryInitializationVisitor.dx = (_jw if [_jw for _jw in (self.animationFactoryInitializationVisitor.dx + (_jw if [_jw for _jw in (-int(self.animationFactoryInitializationVisitor.width) >> (int(2) & 31),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    # throws Exception
    @java_hints(instanceId="int")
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


