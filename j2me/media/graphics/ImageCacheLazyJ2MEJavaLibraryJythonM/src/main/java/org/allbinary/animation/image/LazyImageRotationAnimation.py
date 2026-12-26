# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_new_inner
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class LazyImageRotationAnimation(RotationAnimation):
    SET_REAL_ANIMATION = "setRealAnimation"
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("layoutIndex", 0)
        vars(self).setdefault("instanceId", 0)
        vars(self).setdefault("animationInterfaceFactoryInterface", None)
        vars(self).setdefault("NULL_INDEX_ANIMATION", None)
        vars(self).setdefault("animation", None)
        vars(self).setdefault("scaleProperties", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        self.logUtil = LogUtil.getInstance()
        if "layoutIndex" not in vars(self): self.layoutIndex = 0
        if "instanceId" not in vars(self): self.instanceId = 0
        if "animationInterfaceFactoryInterface" not in vars(self): self.animationInterfaceFactoryInterface = None
        if "NULL_INDEX_ANIMATION" not in vars(self): self.NULL_INDEX_ANIMATION = None
        if "animation" not in vars(self): self.animation = None
        self.scaleProperties = ScaleProperties.instance
    

    @java_hints(layoutIndex="int", instanceId="int", scaleProperties="ScaleProperties", animationInterfaceFactoryInterface="BaseImageAnimationFactory", animationBehavior="AnimationBehavior")
    def __init__(self, layoutIndex, instanceId, scaleProperties, animationInterfaceFactoryInterface, animationBehavior):
        LazyImageRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.NullRotationAnimationFactory import NullRotationAnimationFactory
        from ab.org.allbinary.image.ImageCache import ImageCache
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(LazyImageRotationAnimation, self).__init__(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
        LazyImageRotationAnimation._init_fields(self)
        self.layoutIndex = layoutIndex
        self.instanceId = instanceId
        self.animationInterfaceFactoryInterface = animationInterfaceFactoryInterface
        imageCache = ImageCacheFactory.getInstance()
        imageCache.add(self)
        self.scaleProperties = scaleProperties
        self.NULL_INDEX_ANIMATION = NullRotationAnimationFactory.getFactoryInstance().getInstance(0)
        @java_inherited_overloads
        class ActualRotationAnimation(RotationAnimation):
            def _java_defaults(self):
                vars(self).setdefault("lazyImageRotationAnimation", None)
                vars(self).setdefault("index", 0)

            def _init_fields(self):
                if "lazyImageRotationAnimation" not in vars(self): self.lazyImageRotationAnimation = None
                if "index" not in vars(self): self.index = 0
            

            @java_hints(lazyImageRotationAnimation="LazyImageRotationAnimation")
            def __init__(self, lazyImageRotationAnimation):
                ActualRotationAnimation._java_defaults(self)
                from ab.org.allbinary.math.AngleFactory import AngleFactory
                from ab.org.allbinary.math.AngleInfo import AngleInfo
                from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
                super(ActualRotationAnimation, self).__init__(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
                ActualRotationAnimation._init_fields(self)
                self.lazyImageRotationAnimation = lazyImageRotationAnimation
            

            @java_hints(index="int")
            def setFrame(self, index):
                self.index = index
            

            def getFrame(self):
                return self.index
            

            @java_hints(graphics="Graphics", x="int", y="int")
            def paintXY(self, graphics, x, y):
                from ab.javax.microedition.lcdui.Graphics import Graphics
                from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                try:
                    ImageCacheFactory.getInstance().insertFirst(self._java_outer)
                    self.lazyImageRotationAnimation.animation = self.lazyImageRotationAnimation.NULL_INDEX_ANIMATION
                except Exception as e:
                    logUtil = LogUtil.getInstance()
                    logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
            

            @java_hints(graphics="Graphics", x="int", y="int", z="int")
            def paintThreedXYZ(self, graphics, x, y, z):
                from ab.javax.microedition.lcdui.Graphics import Graphics
                from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                try:
                    ImageCacheFactory.getInstance().insertFirst(self._java_outer)
                    self.lazyImageRotationAnimation.animation = self.lazyImageRotationAnimation.NULL_INDEX_ANIMATION
                except Exception as e:
                    logUtil = LogUtil.getInstance()
                    logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
        self.animation = java_new_inner(self, ActualRotationAnimation, self)
    

    def setRealAnimation(self):
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        try:
            animation = self.animation
            self.animationInterfaceFactoryInterface.setInitialScale(self.scaleProperties)
            self.animation = self.animationInterfaceFactoryInterface.getInstance(self.instanceId)
            self.animation.setState(animation)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, LazyImageRotationAnimation.SET_REAL_ANIMATION, e)
    

    @java_hints(scaleX="float", scaleY="float")
    def setScale(self, scaleX, scaleY):
        self.animation.setScale(scaleX, scaleY)
    

    def getAnimationBehavior(self):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        return self.animation.getAnimationBehavior()
    

    # throws Exception
    @java_hints(gl="GL")
    def set(self, gl):
        from ab.javax.microedition.khronos.opengles.GL import GL
        self.animation.set(gl)
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        self.animation.setAlpha(alpha)
    

    @java_hints(dx="int")
    def setDx(self, dx):
        self.animation.setDx(dx)
    

    @java_hints(dy="int")
    def setDy(self, dy):
        self.animation.setDy(dy)
    

    @java_hints(maxScaleX="float", maxScaleY="float")
    def setMaxScale(self, maxScaleX, maxScaleY):
        self.animation.setMaxScale(maxScaleX, maxScaleY)
    

    def nextRotation(self):
        rotationAnimation = (self.animation)
        rotationAnimation.nextRotation()
    

    def previousRotation(self):
        rotationAnimation = (self.animation)
        rotationAnimation.previousRotation()
    

    def nextRotationX(self):
        rotationAnimation = (self.animation)
        rotationAnimation.nextRotationX()
    

    def previousRotationX(self):
        rotationAnimation = (self.animation)
        rotationAnimation.previousRotationX()
    

    def nextRotationZ(self):
        rotationAnimation = (self.animation)
        rotationAnimation.nextRotationZ()
    

    def previousRotationZ(self):
        rotationAnimation = (self.animation)
        rotationAnimation.previousRotationZ()
    

    @java_hints(basicColor="BasicColor")
    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.animation.changeBasicColor(basicColor)
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.animation.getBasicColorP()
    

    def getChangeBasicColor(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        return self.animation.getChangeBasicColor()
    

    def getChangeColor(self):
        return self.animation.getChangeColor()
    

    def getColor(self):
        return self.animation.getColor()
    

    def getDx(self):
        return self.animation.getDx()
    

    def getDy(self):
        return self.animation.getDy()
    

    def isThreed(self):
        return java_predicate(self.animation, "isThreed")
    

    # throws Exception
    def nextFrame(self):
        self.animation.nextFrame()
    

    def reset(self):
        self.animation.reset()
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.animation.setFrame(index)
    

    def getFrame(self):
        return self.animation.getFrame()
    

    # throws Exception
    def getAnimationSize(self):
        return self.animation.getAnimationSize()
    

    def getSize(self):
        return self.animation.getSize()
    

    def previousFrame(self):
        self.animation.previousFrame()
    

    def isLastFrame(self):
        return java_predicate(self.animation, "isLastFrame")
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        self.animation.setSequence(sequence)
    

    def getSequence(self):
        return self.animation.getSequence()
    

    def getWidth(self):
        return self.animation.getWidth()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        try:
            self.animation.paintXY(graphics, x, y)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
    

    @java_hints(graphics="Graphics", x="int", y="int", z="int")
    def paintThreedXYZ(self, graphics, x, y, z):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        try:
            self.animation.paintThreedXYZ(graphics, x, y, z)
        except Exception as e:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.PROCESS, e)
    

    def toString(self):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        commonSeps = CommonSeps.getInstance()
        image = self.animationInterfaceFactoryInterface.getImage()
        return unicode(StringMaker().append(java_super_call(super(LazyImageRotationAnimation, self), "toString")).append(commonSeps.SPACE).append(image.getName()).append(commonSeps.SPACE).appendint(int(image.getWidth())).append(commonSeps.SPACE).appendint(int(image.getHeight())))

    def __str__(self):
        return self.toString()
# from javax.microedition.khronos.opengles.GL import GL
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.NullRotationAnimationFactory import NullRotationAnimationFactory
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


