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
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.ProceduralAnimationInterfaceFactoryInterface import ProceduralAnimationInterfaceFactoryInterface
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class AllBinarySpriteRotationAnimationFactory(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BaseImageAnimationFactory, ProceduralAnimationInterfaceFactoryInterface))
    def _java_defaults(self):
        vars(self).setdefault("animationFactorySpriteScaleUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
        self.animationFactorySpriteScaleUtil = AnimationFactorySpriteScaleUtil.getInstance()
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createWHDY(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        spriteRotationAnimationFactory = AllBinarySpriteRotationAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), (image.getHeight() >> 2), (image.getHeight() >> 2), 0, 0, animationBehaviorFactory)
        spriteRotationAnimationFactory.initWH(dx, dy)
        return spriteRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createWH(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        return AllBinarySpriteRotationAnimationFactory.createWHDY(image, 0, 0, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createDXY(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        spriteRotationAnimationFactory = AllBinarySpriteRotationAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
        spriteRotationAnimationFactory.init(dx, dy)
        return spriteRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createDXYQ(image, dx, dy, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        spriteRotationAnimationFactory = AllBinarySpriteRotationAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), (image.getHeight() >> 2), (image.getHeight() >> 2), 0, 0, animationBehaviorFactory)
        spriteRotationAnimationFactory.init(dx, dy)
        return spriteRotationAnimationFactory
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createQ(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return AllBinarySpriteRotationAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), (image.getHeight() >> 2), (image.getHeight() >> 2), 0, 0, animationBehaviorFactory)
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def createWHF(image, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return AllBinarySpriteRotationAnimationFactory(image, PrimitiveIntUtil.getArrayInstance(), image.getHeight(), image.getHeight(), 0, 0, animationBehaviorFactory)
    

    @java_hints(image="Image", sequenceArray="list[int]", width="int", height="int", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, sequenceArray, width, height, dx, dy, animationBehaviorFactory):
        AllBinarySpriteRotationAnimationFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        super(AllBinarySpriteRotationAnimationFactory, self).__init__(image, sequenceArray, width, height, dx, dy, animationBehaviorFactory)
        AllBinarySpriteRotationAnimationFactory._init_fields(self)
        if animationBehaviorFactory is AnimationBehaviorFactory.getInstance():
            ForcedLogUtil.log("Using default AnimationBehaviorFactory with IndexedAnimationFactory", self)
    

    @java_hints(dx="int", dy="int")
    def init(self, dx, dy):
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
    

    @java_hints(dx="int", dy="int")
    def initWH(self, dx, dy):
        self.init(dx, dy)
        self.animationFactoryInitializationVisitor.dx = (_jw if [_jw for _jw in (self.animationFactoryInitializationVisitor.dx + java_idiv((_jw if [_jw for _jw in (-self.animationFactoryInitializationVisitor.width,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 5),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.animationFactoryInitializationVisitor.dy = (_jw if [_jw for _jw in (self.animationFactoryInitializationVisitor.dy + java_idiv((_jw if [_jw for _jw in (-self.animationFactoryInitializationVisitor.height,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 5),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.sprite.AllBinarySpriteRotationAnimation import AllBinarySpriteRotationAnimation
        from ab.org.allbinary.animation.image.sprite.AllBinaryAdjustedSpriteRotationAnimation import AllBinaryAdjustedSpriteRotationAnimation
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.Animation import Animation
        sprite = self.animationFactorySpriteScaleUtil.createImage(self.getImage(), self.animationFactoryInitializationVisitor.width, self.animationFactoryInitializationVisitor.height, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        if self.animationFactoryInitializationVisitor.dx != 0 or self.animationFactoryInitializationVisitor.dy != 0:
            return AllBinaryAdjustedSpriteRotationAnimation(sprite, self.getImage(), self.animationFactoryInitializationVisitor.dx, self.animationFactoryInitializationVisitor.dy, self.animationBehaviorFactory.getOrCreateInstance())
        else:
            return AllBinarySpriteRotationAnimation(sprite, self.getImage(), self.animationBehaviorFactory.getOrCreateInstance())
    

    # throws Exception
    @java_hints(animationInterface="Animation")
    def getInstanceAnimation(self, animationInterface):
        from ab.org.allbinary.animation.Animation import Animation
        return self.getInstance(0)
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


