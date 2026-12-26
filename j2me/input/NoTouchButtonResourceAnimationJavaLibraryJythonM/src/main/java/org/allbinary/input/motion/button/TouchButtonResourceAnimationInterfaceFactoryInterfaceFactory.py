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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.resource.BaseResourceAnimationInterfaceFactoryInterfaceFactory import BaseResourceAnimationInterfaceFactoryInterfaceFactory


@java_inherited_overloads
class TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory(BaseResourceAnimationInterfaceFactoryInterfaceFactory):
    

    @staticmethod
    def createFactory():
        return TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory("TouchButton Animations")
    

    @java_hints(name="str")
    def __init__(self, name):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        super(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory, self).__init__(name, StdUtil.getInstance().createHashtable(), StdUtil.getInstance().createHashtable(), StdUtil.getInstance().createHashtable())
    

    # throws Exception
    @java_hints(level="int")
    def init(self, level):
        from ab.org.allbinary.image.ImageCacheFactory import ImageCacheFactory
        self.initImageCache(ImageCacheFactory.getInstance(), level)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", level="int")
    def initImageCache(self, imageCache, level):
        from ab.org.allbinary.image.ImageCache import ImageCache
        if java_predicate(self, "isInitialized"):
            return
        java_super_call(super(TouchButtonResourceAnimationInterfaceFactoryInterfaceFactory, self), "init", level)
    

    @java_hints(level="int")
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
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.opengles.OpenGLFeatureFactory import OpenGLFeatureFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.image.ImageCacheFactory import ImageCacheFactory
# from org.allbinary.logic.StdUtil import StdUtil


