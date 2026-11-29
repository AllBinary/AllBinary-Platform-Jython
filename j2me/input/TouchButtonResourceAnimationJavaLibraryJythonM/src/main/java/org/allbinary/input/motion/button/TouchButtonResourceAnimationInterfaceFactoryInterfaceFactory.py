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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory


@java_inherited_overloads
class TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory(BaseResourceAnimationInterfaceFactoryInterfaceFactory):
    

    @staticmethod
    def createFactory():
        return TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory("TouchButton Animations")
    

    def __init__(self, name):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        super(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory, self).__init__(name, StdUtil.getInstance().createHashtable(), StdUtil.getInstance().createHashtable(), StdUtil.getInstance().createHashtable())
    

    # throws Exception
    def init(self, level):
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        self.initImageCache(ImageCacheFactory.getInstance(), level)
    

    # throws Exception
    def initImageCache(self, imageCache, level):
        from ab.org.allbinary.input.motion.button.TouchButtonBlankResource import TouchButtonBlankResource
        from ab.org.allbinary.input.motion.button.TouchButtonGenericActionResource import TouchButtonGenericActionResource
        from ab.org.allbinary.input.motion.button.TouchButtonStartResource import TouchButtonStartResource
        from ab.org.allbinary.input.motion.button.TouchButtonUpResource import TouchButtonUpResource
        from ab.org.allbinary.input.motion.button.TouchButtonDownResource import TouchButtonDownResource
        from ab.org.allbinary.input.motion.button.TouchButtonTurnLeftResource import TouchButtonTurnLeftResource
        from ab.org.allbinary.input.motion.button.TouchButtonTurnRightResource import TouchButtonTurnRightResource
        from ab.org.allbinary.input.motion.button.TouchButtonStrafeLeftResource import TouchButtonStrafeLeftResource
        from ab.org.allbinary.input.motion.button.TouchButtonStrafeRightResource import TouchButtonStrafeRightResource
        from ab.org.allbinary.input.motion.button.TouchButtonStartResource import TouchButtonStartResource
        from ab.org.allbinary.input.motion.button.TouchButtonStartResource import TouchButtonStartResource
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.image.sprite.OneRowSpriteIndexedAnimationFactory import OneRowSpriteIndexedAnimationFactory
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
        from ab.org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
        from ab.org.allbinary.image.ImageCache import ImageCache
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        from ab.org.allbinary.media.image.ImageCompleteUtil import ImageCompleteUtil
        if java_predicate(self, "isInitialized"):
            return
        portion = 140
        loadingString = unicode(StringMaker().append(unicode(self)).append(" Loading: "))
        index = 0
        progressCanvas = ProgressCanvasFactory.getInstance()
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        touchButtonBlankResource = TouchButtonBlankResource.getInstance()
        touchButtonGenericActionResource = TouchButtonGenericActionResource.getInstance()
        touchButtonStartResource = TouchButtonStartResource.getInstance()
        touchButtonUpResource = TouchButtonUpResource.getInstance()
        touchButtonDownResource = TouchButtonDownResource.getInstance()
        touchButtonTurnLeftResource = TouchButtonTurnLeftResource.getInstance()
        touchButtonTurnRightResource = TouchButtonTurnRightResource.getInstance()
        touchButtonStrafeLeftResource = TouchButtonStrafeLeftResource.getInstance()
        touchButtonStrafeRightResource = TouchButtonStrafeRightResource.getInstance()
        touchButtonBlankResourceImage = imageCache.getWithKey(touchButtonBlankResource.RESOURCE)
        touchButtonGenericActionResourceImage = imageCache.getWithKey(touchButtonGenericActionResource.RESOURCE)
        touchButtonStartResourceImage = imageCache.getWithKey(touchButtonStartResource.RESOURCE)
        touchButtonUpResourceImage = imageCache.getWithKey(touchButtonUpResource.RESOURCE)
        touchButtonDownResourceImage = imageCache.getWithKey(touchButtonDownResource.RESOURCE)
        touchButtonTurnLeftResourceImage = imageCache.getWithKey(touchButtonTurnLeftResource.RESOURCE)
        touchButtonTurnRightResourceImage = imageCache.getWithKey(touchButtonTurnRightResource.RESOURCE)
        touchButtonStrafeLeftResourceImage = imageCache.getWithKey(touchButtonStrafeLeftResource.RESOURCE)
        touchButtonStrafeRightResourceImage = imageCache.getWithKey(touchButtonStrafeRightResource.RESOURCE)
        nullAnimationFactory = NullAnimationFactory.getFactoryInstance()
        if java_predicate(OperatingSystemFactory.getInstance().getOperatingSystemInstance(), "isOverScan"):
            imageCache.getWithKey(TouchButtonStartResource.getInstance().HINT)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil = ImageCompleteUtil.getInstance()
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonBlankResourceImage, touchButtonBlankResource.RESOURCE)
        self.add(touchButtonBlankResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonBlankResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonBlankResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonGenericActionResourceImage, touchButtonGenericActionResource.RESOURCE)
        self.add(touchButtonGenericActionResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonGenericActionResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonGenericActionResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonStartResourceImage, touchButtonStartResource.RESOURCE)
        self.add(touchButtonStartResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonStartResourceImage, AnimationBehaviorFactory.getInstance()))
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonUpResourceImage, touchButtonUpResource.RESOURCE)
        self.add(touchButtonUpResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonUpResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonUpResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonDownResourceImage, touchButtonDownResource.RESOURCE)
        self.add(touchButtonDownResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonDownResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonDownResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonTurnLeftResourceImage, touchButtonTurnLeftResource.RESOURCE)
        self.add(touchButtonTurnLeftResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonTurnLeftResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonTurnLeftResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonTurnRightResourceImage, touchButtonTurnRightResource.RESOURCE)
        self.add(touchButtonTurnRightResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonTurnRightResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonTurnRightResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonStrafeLeftResourceImage, touchButtonStrafeLeftResource.RESOURCE)
        self.add(touchButtonStrafeLeftResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonStrafeLeftResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonStrafeLeftResource.HINT, nullAnimationFactory)
        index = index + 1
        progressCanvas.addPortion(portion, loadingString, (index - 1))
        imageCompleteUtil.waitForImage(touchButtonStrafeRightResourceImage, touchButtonStrafeRightResource.RESOURCE)
        self.add(touchButtonStrafeRightResource.RESOURCE, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonStrafeRightResourceImage, AnimationBehaviorFactory.getInstance()))
        self.add(touchButtonStrafeRightResource.HINT, nullAnimationFactory)
        if java_predicate(OperatingSystemFactory.getInstance().getOperatingSystemInstance(), "isOverScan"):
            touchButtonStartHintResource = imageCache.getWithKey(TouchButtonStartResource.getInstance().HINT)
            self.add(touchButtonStartResource.HINT, OneRowSpriteIndexedAnimationFactory.createFactory(touchButtonStartHintResource, AnimationBehaviorFactory.getInstance()))
        else:
            self.add(touchButtonStartResource.HINT, nullAnimationFactory)
        java_super_call(super(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory, self), "init", level)
    

    def isLoadingLevel(self, level):
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if level == resourceLoadingLevelFactory.LOAD_TOUCH.getLevel():
            return True
        else:
            return java_super_call(super(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory, self), "isLoadingLevel", level)
    

    def isFeature(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
        if not (Features.getInstance().isDefault(OpenGLFeatureFactory.getInstance().OPENGL)):
            return True
        else:
            return False
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.image.sprite.OneRowSpriteIndexedAnimationFactory import OneRowSpriteIndexedAnimationFactory
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvas import ProgressCanvas
# from org.allbinary.graphics.canvas.transition.progress.ProgressCanvasFactory import ProgressCanvasFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.media.image.ImageCompleteUtil import ImageCompleteUtil


