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
# package org.allbinary.animation.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.animation.resource.FeatureResourceAnimationInterfaceFactoryInterface import FeatureResourceAnimationInterfaceFactoryInterface


class BaseResourceAnimationInterfaceFactoryInterfaceFactory(FeatureResourceAnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "hashtable" not in vars(self): self.hashtable = None
        if "rectangleHashtable" not in vars(self): self.rectangleHashtable = None
        if "rectangleArrayOfArraysHashtable" not in vars(self): self.rectangleArrayOfArraysHashtable = None
        if "name" not in vars(self): self.name = None
        if "initialized" not in vars(self): self.initialized = False
    

    @java_hints(name="str", hashtable="ABHashtable[object, object]", rectangleHashtable="ABHashtable[object, object]", rectangleArrayHashtable="ABHashtable[object, object]")
    def __init__(self, name, hashtable, rectangleHashtable, rectangleArrayHashtable):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        BaseResourceAnimationInterfaceFactoryInterfaceFactory._init_fields(self)
        self.hashtable = hashtable
        self.rectangleHashtable = rectangleHashtable
        self.rectangleArrayOfArraysHashtable = rectangleArrayHashtable
        self.name = name
    

    def getName(self):
        return self.name
    

    # throws Exception
    @java_hints(level="int")
    def init(self, level):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(StringMaker().append("Available List of Animations: ").append(unicode(self.hashtable))), self, commonStrings.INIT)
        self.setInitialized(True)
    

    # throws Exception
    @java_hints(imageCache="ImageCache", level="int")
    def initImageCache(self, imageCache, level):
        from ab.org.allbinary.image.ImageCache import ImageCache
        pass
    

    # throws Exception
    @java_hints(resource="str", animationInterfaceFactoryInterface="BasicAnimationInterfaceFactoryInterface")
    def add(self, resource, animationInterfaceFactoryInterface):
        from ab.org.allbinary.animation.BasicAnimationInterfaceFactoryInterface import BasicAnimationInterfaceFactoryInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if self.hashtable.containsKey(resource):
            raise Exception(unicode(StringMaker().append("Resource Already Created: ").append(resource)))
        self.hashtable.put(resource, animationInterfaceFactoryInterface)
    

    # throws Exception
    @java_hints(resource="str")
    def getBasicAnimationInterfaceFactoryInstance(self, resource):
        from ab.org.allbinary.animation.BasicAnimationInterfaceFactoryInterface import BasicAnimationInterfaceFactoryInterface
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        basicAnimationInterfaceFactoryInterfaceCanBeNull = self.hashtable.get(resource)
        if basicAnimationInterfaceFactoryInterfaceCanBeNull is None:
            return NullAnimationFactory.NULL_NOT_FOR_USE_ANIMATION_FACTORY
        return basicAnimationInterfaceFactoryInterfaceCanBeNull
    

    # throws Exception
    @java_hints(resource="str")
    def getRectangle(self, resource):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        rectangleCanBeNull = self.rectangleHashtable.get(resource)
        if rectangleCanBeNull is None:
            return RectangleFactory.SINGLETON
        return rectangleCanBeNull
    

    # throws Exception
    @java_hints(resource="str", rectangle="Rectangle")
    def addRectangle(self, resource, rectangle):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        self.rectangleHashtable.put(resource, rectangle)
    

    # throws Exception
    @java_hints(resource="str")
    def getRectangleArrayOfArrays(self, resource):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        valueCanBeNull = self.rectangleArrayOfArraysHashtable.get(resource)
        if valueCanBeNull is not None:
            rectangleArrayOfArrays = valueCanBeNull
            return rectangleArrayOfArrays
        else:
            return RectangleFactory.ARRAY_OF_ARRAYS
    

    # throws Exception
    @java_hints(resource="str", rectangleArrayOfArrays="list[list[Rectangle]]")
    def addRectangleArrayOfArrays(self, resource, rectangleArrayOfArrays):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        self.rectangleArrayOfArraysHashtable.put(resource, rectangleArrayOfArrays)
    

    def isFeature(self):
        return False
    

    @java_hints(level="int")
    def isLoadingLevel(self, level):
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        resourceLoadingLevelFactory = ResourceLoadingLevelFactory.getInstance()
        if level == resourceLoadingLevelFactory.LOAD_ALL.getLevel():
            return True
        else:
            return False
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        return unicode(StringMaker().append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(self))).append(CommonSeps.getInstance().SEMICOLON).append(CommonSeps.getInstance().SPACE).append(self.name))

    def __str__(self):
        return self.toString()
    

    def getHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.hashtable
    

    def getRectangleHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.rectangleHashtable
    

    def getRectangleArrayOfArraysHashtable(self):
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        return self.rectangleArrayOfArraysHashtable
    

    @java_hints(initialized="bool")
    def setInitialized(self, initialized):
        self.initialized = initialized
    

    def isInitialized(self):
        return self.initialized
# from org.allbinary.animation.BasicAnimationInterfaceFactoryInterface import BasicAnimationInterfaceFactoryInterface
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.image.ImageCache import ImageCache
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable


