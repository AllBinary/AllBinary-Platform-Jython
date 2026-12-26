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
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.resource.FeaturedResourceFactory import FeaturedResourceFactory


@java_inherited_overloads
class FeaturedAnimationInterfaceFactoryInterfaceFactory(FeaturedResourceFactory):
    INSTANCE = None
    

    def __init__(self):
        super(FeaturedAnimationInterfaceFactoryInterfaceFactory, self).__init__()
    

    @staticmethod
    def getInstance():
        return FeaturedAnimationInterfaceFactoryInterfaceFactory.INSTANCE
    

    # throws Exception
    @java_hints(resource="str")
    def getRectangle(self, resource):
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        return self.getRectangleXY(resource, 0, 0)
    

    # throws Exception
    @java_hints(resource="str", x="int", y="int")
    def getRectangleXY(self, resource, x, y):
        from ab.org.allbinary.animation.resource.FeatureResourceAnimationInterfaceFactoryInterface import FeatureResourceAnimationInterfaceFactoryInterface
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.graphics.PointFactory import PointFactory
        from ab.org.allbinary.graphics.Rectangle import Rectangle
        from ab.org.allbinary.graphics.RectangleFactory import RectangleFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        pointFactory = PointFactory.getInstance()
        list_ = self.getList()
        scale = int(GameConfigurationCentral.getInstance().SCALE.getValue())
        size = self.getList().size()
        for index in range(0, size):
            featureInterface = list_.objectArray[index]
            if java_predicate(featureInterface, "isFeature"):
                rectangle = featureInterface.getRectangle(resource)
                if rectangle is not RectangleFactory.SINGLETON:
                    return Rectangle(pointFactory.createXY(x, y), ((rectangle.getWidth() * scale) >> 1), ((rectangle.getHeight() * scale) >> 1))
        raise Exception(unicode(StringMaker().append("No rectangle available for current feature selection or Resource: ").append(resource)))
    

    # throws Exception
    @java_hints(resource="str")
    def getProcedural(self, resource):
        return self.getBasicAnimationInterfaceFactoryInstance(resource)
    

    # throws Exception
    @java_hints(resource="str")
    def get(self, resource):
        return self.getBasicAnimationInterfaceFactoryInstance(resource)
    

    # throws Exception
    @java_hints(resource="str")
    def getBasicAnimationInterfaceFactoryInstance(self, resource):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.resource.FeatureResourceAnimationInterfaceFactoryInterface import FeatureResourceAnimationInterfaceFactoryInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = self.getList()
        resourceTypeAvailableList = BasicArrayListD()
        size = self.getList().size()
        featureInterface = None
        animationInterfaceFactoryInterface = None
        for index in range(0, size):
            featureInterface = list_.objectArray[index]
            if java_predicate(featureInterface, "isFeature"):
                resourceTypeAvailableList.add(featureInterface)
                animationInterfaceFactoryInterface = featureInterface.getBasicAnimationInterfaceFactoryInstance(resource)
                if animationInterfaceFactoryInterface is not NullAnimationFactory.NULL_NOT_FOR_USE_ANIMATION_FACTORY:
                    return animationInterfaceFactoryInterface
        if resourceTypeAvailableList.size() > 0:
            NO_ANIMATION_AVAILABLE_FROM = "No animation available from: "
            FOR_FACTORIES = " factories: "
            FOR_RESOURCE = " for Resource: "
            HAS_KEY = " has: "
            RESOURCES_LABEL = " resources "
            stringBuffer = StringMaker()
            stringBuffer.append(NO_ANIMATION_AVAILABLE_FROM)
            stringBuffer.appendint(resourceTypeAvailableList.size())
            stringBuffer.append(CommonSeps.getInstance().FORWARD_SLASH)
            stringBuffer.appendint(size)
            stringBuffer.append(FOR_FACTORIES)
            size2 = resourceTypeAvailableList.size()
            for index in range(0, size2):
                stringBuffer.append(unicode(resourceTypeAvailableList.get(index)))
                stringBuffer.append(CommonSeps.getInstance().COMMA_SEP)
            stringBuffer.append(FOR_RESOURCE)
            stringBuffer.append(resource)
            for index in range(0, size):
                stringBuffer.append(CommonSeps.getInstance().NEW_LINE)
                featureInterface = list_.objectArray[index]
                if java_predicate(featureInterface, "isFeature"):
                    stringBuffer.append(StringUtil.getInstance().toString(featureInterface))
                    stringBuffer.append(HAS_KEY)
                    stringBuffer.appendint(featureInterface.getHashtable().size())
                    stringBuffer.append(RESOURCES_LABEL)
            raise Exception(unicode(stringBuffer))
        else:
            stringBuffer = StringMaker()
            for index in range(0, size):
                featureInterface = list_.objectArray[index]
                stringBuffer.append(unicode(featureInterface))
                stringBuffer.append(CommonSeps.getInstance().SPACE)
            result = unicode(stringBuffer)
            stringBuffer.delete(0, stringBuffer.length())
            raise Exception(unicode(stringBuffer.append("No feature resource type available for Resource: ").append(resource).append(" Resource Factories Available: ").append(result)))
# from org.allbinary.animation.resource.FeatureResourceAnimationInterfaceFactoryInterface import FeatureResourceAnimationInterfaceFactoryInterface
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.graphics.PointFactory import PointFactory
# from org.allbinary.graphics.Rectangle import Rectangle
# from org.allbinary.graphics.RectangleFactory import RectangleFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _FeaturedAnimationInterfaceFactoryInterfaceFactory_INSTANCE():
    return FeaturedAnimationInterfaceFactoryInterfaceFactory()

lazy_static(FeaturedAnimationInterfaceFactoryInterfaceFactory, "INSTANCE", _FeaturedAnimationInterfaceFactoryInterfaceFactory_INSTANCE)

